#!/usr/bin/env python3
"""Roll out MCPize native x402 per-call pricing ($0.01 USDC on Base) to active servers.

Reads MCPize developer auth from /home/paseo/.secrets/mcpize-dev-session.json and
recipient wallet from /home/paseo/.secrets/apihub-wallet.txt (never prints tokens),
queries all active MCPize servers owned by the developer, discovers each server's
live tool list, builds the x402 pricing config alongside existing subscription tiers,
PATCHes servers.pricing, and verifies live HTTP 402 challenges on every server.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

DEFAULT_SESSION_PATH = Path("/home/paseo/.secrets/mcpize-dev-session.json")
DEFAULT_WALLET_PATH = Path("/home/paseo/.secrets/apihub-wallet.txt")
DEFAULT_SECRETS_DIR = Path("/home/paseo/.secrets")
DEFAULT_DEVELOPER_ID = "c51673f1-63c4-4642-84e9-4e359938cbf9"
DEFAULT_PRICE_USDC = "0.01"
DEFAULT_MAX_AMOUNT_ATOMIC = "10000"
BASE_USDC_CONTRACT = "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913"
PRIORITY_SLUGS = (
    "ad-library-intelligence",
    "reddit-posts-search-comments",
    "jobs-data-intelligence",
)
MAX_TOOL_DESC_LEN = 240
USER_AGENT = "mcpize-x402-rollout/1.0"

# Known slug -> consumer key filename overrides when filename differs from slug.
CONSUMER_KEY_ALIASES: dict[str, str] = {
    "ad-library-intelligence": "mcpize-consumer-key-ad-library.txt",
    "cars-data-intelligence": "mcpize-consumer-key-cars.txt",
    "developer-data-intelligence": "mcpize-consumer-key-developer-tools.txt",
    "facebook-profile-scraper-mcp": "mcpize-consumer-key-facebook-profile.txt",
    "instagram-video-downloader-mcp": "mcpize-consumer-key-instagram-video.txt",
    "job-search-remote-german-jobs": "mcpize-consumer-key-job-search.txt",
    "jobs-data-intelligence": "mcpize-consumer-key-jobs.txt",
    "leads-company-data": "mcpize-consumer-key-leads.txt",
    "pricesentry-competitor-price-alerts": "mcpize-consumer-key-pricesentry.txt",
    "real-estate-listings": "mcpize-consumer-key-real-estate-1.txt",
    "reddit-posts-search-comments": "mcpize-consumer-key-reddit.txt",
    "reviews-and-travel-data": "mcpize-consumer-key-reviews-travel.txt",
    "shopping-prices-listings": "mcpize-consumer-key-shopping-2.txt",
    "sports-data-intelligence": "mcpize-consumer-key-sports-1.txt",
    "threads-user-posts-history": "mcpize-consumer-key-threads.txt",
}


def load_session(path: Path) -> dict[str, Any]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if data.get("expires_at", 0) < int(time.time()) + 60 and data.get("refresh_token"):
        req = urllib.request.Request(
            "https://be.mcpize.com/auth/v1/token?grant_type=refresh_token",
            data=json.dumps({"refresh_token": data["refresh_token"]}).encode("utf-8"),
            headers={
                "apikey": data["anon"],
                "Content-Type": "application/json",
                "User-Agent": USER_AGENT,
            },
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=15) as resp:
            refreshed = json.loads(resp.read().decode("utf-8"))
        data["access_token"] = refreshed["access_token"]
        if refreshed.get("refresh_token"):
            data["refresh_token"] = refreshed["refresh_token"]
        if refreshed.get("expires_at"):
            data["expires_at"] = refreshed["expires_at"]
        path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    return data


def _mcpize_headers(session: dict[str, Any], extra: dict[str, str] | None = None) -> dict[str, str]:
    hdr = {
        "apikey": session["anon"],
        "Authorization": f"Bearer {session['access_token']}",
        "Accept": "application/json",
        "User-Agent": USER_AGENT,
    }
    if extra:
        hdr.update(extra)
    return hdr


def fetch_developer_servers(
    session: dict[str, Any],
    developer_id: str = DEFAULT_DEVELOPER_ID,
) -> list[dict[str, Any]]:
    select = (
        "id,slug,name,status,listed,is_free,pricing,endpoint_url,mcp_path,"
        "subscribers_count,revenue_share_pct,health_status,stripe_product_id"
    )
    url = (
        f"https://be.mcpize.com/rest/v1/servers"
        f"?developer_id=eq.{urllib.parse.quote(developer_id)}"
        f"&select={select}&limit=200"
    )
    req = urllib.request.Request(url, headers=_mcpize_headers(session))
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def has_x402_enabled(server: dict[str, Any]) -> bool:
    pricing = server.get("pricing")
    return isinstance(pricing, dict) and pricing.get("protocol") == "x402"


def sort_rollout_servers(
    servers: list[dict[str, Any]],
    priority_slugs: tuple[str, ...] = PRIORITY_SLUGS,
) -> list[dict[str, Any]]:
    """Order rollout targets: priority high-demand slugs first, then subscribers desc, listed, slug."""
    prio_rank = {slug: idx for idx, slug in enumerate(priority_slugs)}

    def _key(s: dict[str, Any]) -> tuple[int, int, int, str]:
        slug = s.get("slug") or ""
        is_prio = 0 if slug in prio_rank else 1
        p_idx = prio_rank.get(slug, len(priority_slugs))
        subs = int(s.get("subscribers_count") or 0)
        listed = 0 if s.get("listed") else 1
        return (is_prio, p_idx, -subs, listed, slug)  # type: ignore[return-value]

    return sorted(servers, key=_key)


def build_upstream_mcp_url(endpoint_url: str | None, mcp_path: str | None) -> str | None:
    """Combine endpoint_url and mcp_path without duplicating trailing path segments."""
    if not endpoint_url:
        return None
    base = endpoint_url.rstrip("/")
    path = (mcp_path or "/mcp").strip()
    if not path.startswith("/"):
        path = "/" + path
    if base.endswith(path):
        return base
    return base + path


def _compact_description(desc: str | None, fallback_name: str) -> str:
    text = re.sub(r"\s+", " ", (desc or "").strip())
    if not text:
        return f"Call {fallback_name}."
    if len(text) <= MAX_TOOL_DESC_LEN:
        return text
    cut = text[: MAX_TOOL_DESC_LEN - 1].rsplit(" ", 1)[0].rstrip(" ,;:-")
    return (cut or text[: MAX_TOOL_DESC_LEN - 1]) + "."


def build_x402_pricing(
    tools: list[dict[str, Any]],
    recipient: str,
    price_usdc: str = DEFAULT_PRICE_USDC,
) -> dict[str, Any]:
    """Build MCPize native x402 pricing JSON for a server's tools."""
    if not tools:
        raise ValueError("Cannot build x402 pricing with an empty tool list")
    if not re.fullmatch(r"0x[0-9a-fA-F]{40}", recipient):
        raise ValueError(f"Invalid EVM recipient address: {recipient}")
    entries: list[dict[str, str]] = []
    seen: set[str] = set()
    for tool in tools:
        name = (tool.get("name") or "").strip()
        if not name or name in seen:
            continue
        seen.add(name)
        entries.append(
            {
                "name": name,
                "price": price_usdc,
                "description": _compact_description(tool.get("description"), name),
            }
        )
    if not entries:
        raise ValueError("No valid named tools found to build x402 pricing")
    return {
        "protocol": "x402",
        "network": "base",
        "asset": "usdc",
        "recipient": recipient,
        "tools": entries,
    }


def _parse_mcp_json_or_sse(body: str) -> dict[str, Any]:
    stripped = body.lstrip()
    if stripped.startswith("{"):
        return json.loads(stripped)
    for line in body.splitlines():
        if line.startswith("data: "):
            candidate = line[6:].strip()
            if candidate.startswith("{"):
                return json.loads(candidate)
    raise ValueError(f"Unable to parse MCP response: {body[:160]}")


def _find_consumer_key(slug: str, secrets_dir: Path = DEFAULT_SECRETS_DIR) -> str | None:
    candidates = [
        secrets_dir / f"mcpize-consumer-key-{slug}.txt",
    ]
    alias = CONSUMER_KEY_ALIASES.get(slug)
    if alias:
        candidates.insert(0, secrets_dir / alias)
    for path in candidates:
        if path.is_file():
            raw = path.read_text(encoding="utf-8").strip().splitlines()
            if raw and raw[0].strip():
                return raw[0].strip()
    return None


def discover_server_tools(
    server: dict[str, Any],
    secrets_dir: Path = DEFAULT_SECRETS_DIR,
    timeout: int = 15,
) -> tuple[list[dict[str, Any]], str]:
    """Discover a server's live MCP tool list via upstream endpoint or MCPize gateway."""
    slug = server["slug"]
    payload = json.dumps(
        {"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {}}
    ).encode("utf-8")
    base_hdr = {
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
        "User-Agent": USER_AGENT,
    }

    attempts: list[tuple[str, str, dict[str, str]]] = []
    upstream_url = build_upstream_mcp_url(server.get("endpoint_url"), server.get("mcp_path"))
    if upstream_url:
        attempts.append(("upstream", upstream_url, dict(base_hdr)))
    gateway_url = f"https://{slug}.mcpize.run/mcp"
    attempts.append(("mcpize_keyless", gateway_url, dict(base_hdr)))
    consumer_key = _find_consumer_key(slug, secrets_dir)
    if consumer_key:
        hdr_auth = dict(base_hdr)
        hdr_auth["Authorization"] = f"Bearer {consumer_key}"
        attempts.append(("mcpize_consumer_key", gateway_url, hdr_auth))

    errors: list[str] = []
    for source, url, hdr in attempts:
        try:
            req = urllib.request.Request(url, data=payload, headers=hdr, method="POST")
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                parsed = _parse_mcp_json_or_sse(resp.read().decode("utf-8", "replace"))
            tools = parsed.get("result", {}).get("tools")
            if isinstance(tools, list) and tools:
                return tools, source
            errors.append(f"{source}: empty tools list")
        except Exception as exc:
            errors.append(f"{source}: {exc}")

    raise RuntimeError(f"Failed to discover tools for {slug}: {'; '.join(errors)}")


def patch_server_pricing(
    server_id: str,
    pricing: dict[str, Any],
    session: dict[str, Any],
    timeout: int = 20,
) -> dict[str, Any]:
    """PATCH only the `pricing` column on a server record, leaving subscription fields untouched."""
    url = f"https://be.mcpize.com/rest/v1/servers?id=eq.{urllib.parse.quote(server_id)}"
    req = urllib.request.Request(
        url,
        data=json.dumps({"pricing": pricing}).encode("utf-8"),
        headers=_mcpize_headers(
            session,
            {
                "Content-Type": "application/json",
                "Prefer": "return=representation",
            },
        ),
        method="PATCH",
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        rows = json.loads(resp.read().decode("utf-8"))
    if not rows:
        raise RuntimeError(f"PATCH pricing returned empty response for server_id={server_id}")
    return rows[0]


def verify_x402_challenge(
    slug: str,
    tool_name: str,
    expected_recipient: str,
    expected_amount_atomic: str = DEFAULT_MAX_AMOUNT_ATOMIC,
    timeout: int = 20,
) -> dict[str, Any]:
    """Send a keyless tools/call and verify HTTP 402 with Base USDC x402 challenge."""
    url = f"https://{slug}.mcpize.run/mcp"
    body = json.dumps(
        {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "tools/call",
            "params": {"name": tool_name, "arguments": {}},
        }
    ).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=body,
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
            "User-Agent": USER_AGENT,
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return {
                "ok": False,
                "status": resp.status,
                "tool_name": tool_name,
                "error": f"Expected HTTP 402, got HTTP {resp.status}",
            }
    except urllib.error.HTTPError as err:
        raw = err.read().decode("utf-8", "replace")
        if err.code != 402:
            return {
                "ok": False,
                "status": err.code,
                "tool_name": tool_name,
                "error": f"Expected HTTP 402, got HTTP {err.code}: {raw[:160]}",
            }
        return validate_402_payload(
            raw=raw,
            tool_name=tool_name,
            expected_recipient=expected_recipient,
            expected_amount_atomic=expected_amount_atomic,
        )
    except Exception as exc:
        return {
            "ok": False,
            "status": None,
            "tool_name": tool_name,
            "error": str(exc),
        }


def validate_402_payload(
    *,
    raw: str,
    tool_name: str,
    expected_recipient: str,
    expected_amount_atomic: str = DEFAULT_MAX_AMOUNT_ATOMIC,
) -> dict[str, Any]:
    """Validate an HTTP 402 x402 challenge JSON payload."""
    try:
        payload = json.loads(raw)
    except json.JSONDecodeError as exc:
        return {
            "ok": False,
            "status": 402,
            "tool_name": tool_name,
            "error": f"Invalid JSON in 402 response: {exc}",
        }
    accepts = payload.get("accepts")
    if not isinstance(accepts, list) or not accepts:
        return {
            "ok": False,
            "status": 402,
            "tool_name": tool_name,
            "error": "Missing accepts array in 402 response",
        }
    offer = accepts[0]
    checks = {
        "x402Version": payload.get("x402Version") == 1,
        "scheme": offer.get("scheme") == "exact",
        "network": offer.get("network") == "base",
        "maxAmountRequired": str(offer.get("maxAmountRequired")) == str(expected_amount_atomic),
        "asset": (offer.get("asset") or "").lower() == BASE_USDC_CONTRACT.lower(),
        "payTo": (offer.get("payTo") or "").lower() == expected_recipient.lower(),
    }
    ok = all(checks.values())
    return {
        "ok": ok,
        "status": 402,
        "tool_name": tool_name,
        "network": offer.get("network"),
        "maxAmountRequired": offer.get("maxAmountRequired"),
        "payTo": offer.get("payTo"),
        "checks": checks,
        "error": None if ok else f"Failed checks: {[k for k, v in checks.items() if not v]}",
    }


def render_rollout_markdown(report: dict[str, Any]) -> str:
    lines = [
        "# MCPize Native x402 Rollout Report",
        "",
        f"- **Timestamp (UTC):** {report['timestamp']}",
        f"- **Mode:** `{report['mode']}`",
        f"- **Recipient (Base USDC):** `{report['recipient']}`",
        f"- **Price per tool call:** `${report['price_usdc']} USDC` (`{DEFAULT_MAX_AMOUNT_ATOMIC}` atomic)",
        f"- **Active servers total:** {report['summary']['active_total']}",
        f"- **Already x402-enabled:** {report['summary']['already_enabled']}",
        f"- **Targeted for rollout:** {report['summary']['targeted']}",
        f"- **Patched successfully:** {report['summary']['patched']}",
        f"- **HTTP 402 verified (all checked):** {report['summary']['verified_402']}/{report['summary']['checked_402']}",
        f"- **Subscription fields preserved:** {report['summary']['subscriptions_preserved']}",
        f"- **Errors:** {report['summary']['errors']}",
        "",
        "| # | Slug | Action | Subs | Listed | Tools | Sample Tool | HTTP 402 | Sub Preserved |",
        "| --- | --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for idx, item in enumerate(report["servers"], 1):
        v = item.get("verify_402") or {}
        v_str = "PASS (402)" if v.get("ok") else (f"FAIL ({v.get('error')})" if v else "skipped")
        sub_str = "yes" if item.get("subscription_preserved", True) else "NO"
        lines.append(
            f"| {idx} | `{item['slug']}` | {item['action']} | {item.get('subscribers_count', 0)} | "
            f"{'yes' if item.get('listed') else 'no'} | {item.get('tool_count', 0)} | "
            f"`{item.get('sample_tool') or '-'}` | {v_str} | {sub_str} |"
        )
    lines.append("")
    return "\n".join(lines)


def run_rollout(
    *,
    apply: bool,
    verify_existing: bool,
    slugs_filter: list[str] | None,
    limit: int | None,
    session_path: Path,
    wallet_path: Path,
    secrets_dir: Path,
    developer_id: str,
    price_usdc: str,
    max_workers: int = 8,
) -> dict[str, Any]:
    recipient = wallet_path.read_text(encoding="utf-8").strip().splitlines()[0].strip()
    session = load_session(session_path)
    all_servers = fetch_developer_servers(session, developer_id=developer_id)
    active = [s for s in all_servers if s.get("status") == "active"]
    already = [s for s in active if has_x402_enabled(s)]
    pending = sort_rollout_servers([s for s in active if not has_x402_enabled(s)])

    if slugs_filter:
        wanted = set(slugs_filter)
        pending = [s for s in pending if s["slug"] in wanted]
        already = [s for s in already if s["slug"] in wanted]
    if limit is not None:
        pending = pending[:limit]

    results: list[dict[str, Any]] = []
    patched_count = 0
    error_count = 0

    # Discover tools concurrently for pending servers
    discovered: dict[str, tuple[list[dict[str, Any]] | None, str | None, str | None]] = {}

    def _discover_one(srv: dict[str, Any]) -> tuple[str, list[dict[str, Any]] | None, str | None, str | None]:
        try:
            tools, source = discover_server_tools(srv, secrets_dir=secrets_dir)
            return srv["slug"], tools, source, None
        except Exception as exc:
            return srv["slug"], None, None, str(exc)

    with concurrent.futures.ThreadPoolExecutor(max_workers=max_workers) as ex:
        for slug, tools, source, err in ex.map(_discover_one, pending):
            discovered[slug] = (tools, source, err)

    # Process pending servers in strict priority order
    for srv in pending:
        slug = srv["slug"]
        tools, source, err = discovered[slug]
        before_sub = {
            "is_free": srv.get("is_free"),
            "stripe_product_id": srv.get("stripe_product_id"),
            "status": srv.get("status"),
            "listed": srv.get("listed"),
        }
        entry: dict[str, Any] = {
            "id": srv["id"],
            "slug": slug,
            "subscribers_count": srv.get("subscribers_count") or 0,
            "listed": bool(srv.get("listed")),
            "discovery_source": source,
            "tool_count": len(tools) if tools else 0,
            "sample_tool": tools[0]["name"] if tools else None,
            "action": "dry_run" if not apply else "pending",
            "subscription_preserved": True,
            "verify_402": None,
            "error": err,
        }
        if err or not tools:
            entry["action"] = "error"
            error_count += 1
            results.append(entry)
            continue

        pricing = build_x402_pricing(tools, recipient=recipient, price_usdc=price_usdc)
        if apply:
            try:
                updated = patch_server_pricing(srv["id"], pricing, session)
                after_sub = {
                    "is_free": updated.get("is_free"),
                    "stripe_product_id": updated.get("stripe_product_id"),
                    "status": updated.get("status"),
                    "listed": updated.get("listed"),
                }
                entry["subscription_preserved"] = before_sub == after_sub
                entry["action"] = "patched"
                patched_count += 1
            except Exception as exc:
                entry["action"] = "error"
                entry["error"] = str(exc)
                error_count += 1
        results.append(entry)

    # Optionally include already-enabled servers for full-fleet 402 verification
    if verify_existing:
        for srv in sort_rollout_servers(already):
            p_tools = (srv.get("pricing") or {}).get("tools") or []
            sample = p_tools[0]["name"] if p_tools else None
            results.append(
                {
                    "id": srv["id"],
                    "slug": srv["slug"],
                    "subscribers_count": srv.get("subscribers_count") or 0,
                    "listed": bool(srv.get("listed")),
                    "discovery_source": "existing_pricing",
                    "tool_count": len(p_tools),
                    "sample_tool": sample,
                    "action": "already_enabled",
                    "subscription_preserved": True,
                    "verify_402": None,
                    "error": None,
                }
            )

    # Verify HTTP 402 challenges concurrently for all patched & existing servers
    to_verify = [
        item
        for item in results
        if item["action"] in ("patched", "already_enabled") and item.get("sample_tool")
    ]
    if to_verify:
        if apply and patched_count > 0:
            # Brief propagation pause so MCPize gateway reloads updated pricing
            time.sleep(2.0)

        def _verify_one(item: dict[str, Any]) -> tuple[str, dict[str, Any]]:
            res = verify_x402_challenge(
                slug=item["slug"],
                tool_name=item["sample_tool"],
                expected_recipient=recipient,
            )
            if not res["ok"] and apply:
                time.sleep(2.0)
                res = verify_x402_challenge(
                    slug=item["slug"],
                    tool_name=item["sample_tool"],
                    expected_recipient=recipient,
                )
            return item["slug"], res

        with concurrent.futures.ThreadPoolExecutor(max_workers=max_workers) as ex:
            verifications = dict(ex.map(_verify_one, to_verify))
        for item in to_verify:
            v = verifications[item["slug"]]
            item["verify_402"] = v
            if not v["ok"]:
                error_count += 1

    verified_402 = sum(1 for item in to_verify if (item.get("verify_402") or {}).get("ok"))
    subs_preserved = all(item.get("subscription_preserved", True) for item in results)

    return {
        "timestamp": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "mode": "apply" if apply else "dry_run",
        "developer_id": developer_id,
        "recipient": recipient,
        "price_usdc": price_usdc,
        "summary": {
            "active_total": len(active),
            "already_enabled": len(already),
            "targeted": len(pending),
            "patched": patched_count,
            "checked_402": len(to_verify),
            "verified_402": verified_402,
            "subscriptions_preserved": subs_preserved,
            "errors": error_count,
        },
        "servers": results,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Enable native x402 ($0.01 USDC on Base) on active MCPize servers."
    )
    parser.add_argument("--apply", action="store_true", help="PATCH live MCPize servers (default is dry-run)")
    parser.add_argument(
        "--verify-existing",
        action="store_true",
        help="Also verify live HTTP 402 challenges on already x402-enabled servers",
    )
    parser.add_argument("--slugs", nargs="*", default=None, help="Restrict to specific server slugs")
    parser.add_argument("--limit", type=int, default=None, help="Max pending servers to process")
    parser.add_argument("--session", type=Path, default=DEFAULT_SESSION_PATH)
    parser.add_argument("--wallet-file", type=Path, default=DEFAULT_WALLET_PATH)
    parser.add_argument("--secrets-dir", type=Path, default=DEFAULT_SECRETS_DIR)
    parser.add_argument("--developer-id", default=DEFAULT_DEVELOPER_ID)
    parser.add_argument("--price-usdc", default=DEFAULT_PRICE_USDC)
    parser.add_argument("--output-json", type=Path, default=None)
    parser.add_argument("--output-md", type=Path, default=None)
    args = parser.parse_args(argv)

    report = run_rollout(
        apply=args.apply,
        verify_existing=args.verify_existing,
        slugs_filter=args.slugs,
        limit=args.limit,
        session_path=args.session,
        wallet_path=args.wallet_file,
        secrets_dir=args.secrets_dir,
        developer_id=args.developer_id,
        price_usdc=args.price_usdc,
    )

    if args.output_json:
        args.output_json.parent.mkdir(parents=True, exist_ok=True)
        args.output_json.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    if args.output_md:
        args.output_md.parent.mkdir(parents=True, exist_ok=True)
        args.output_md.write_text(render_rollout_markdown(report), encoding="utf-8")

    print(json.dumps(report["summary"], indent=2))
    return 0 if report["summary"]["errors"] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
