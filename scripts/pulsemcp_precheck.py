#!/usr/bin/env python3
"""PulseMCP pre-submission gate: schema, cost/cap, compact output, health, and README GEO/UTM checks.

Validates the four flagship hosted MCP servers prepared for PulseMCP:
- ad-library-intelligence
- socialblade-creator-stats
- reddit-posts-search-comments
- listingrail
"""

from __future__ import annotations

import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

from scripts.validate_mcp_schemas import (
    parse_mcp_response,
    validate_server_json,
    validate_tools_list,
)

REPO_ROOT = Path(__file__).resolve().parent.parent

SUBMITTED_SERVERS: dict[str, dict[str, Any]] = {
    "ad-library-intelligence": {
        "title": "Ad Library Intelligence MCP: Meta, Google & LinkedIn Ads",
        "url": "https://ad-library-intelligence.mcpize.run/mcp",
        "key_file": "/home/paseo/.secrets/mcpize-consumer-key-ad-library.txt",
        "health_tool": "get_ads_txt",
        "health_args": {"domains": ["nytimes.com"], "limit": 3},
    },
    "socialblade-creator-stats": {
        "title": "SocialBlade Creator Stats MCP: YouTube, TikTok & Instagram",
        "url": "https://socialblade-creator-stats.mcpize.run/mcp",
        "key_file": "/home/paseo/.secrets/mcpize-consumer-key.txt",
        "health_tool": "get_creator_stats",
        "health_args": {"profiles": ["@mkbhd"]},
    },
    "reddit-posts-search-comments": {
        "title": "Reddit Data MCP: Comment Trees & Date-Range Search",
        "url": "https://reddit-posts-search-comments.mcpize.run/mcp",
        "key_file": "/home/paseo/.secrets/mcpize-consumer-key-reddit.txt",
        "health_tool": "get_subreddit_posts",
        "health_args": {"subreddits": ["python"], "sort": "hot", "max_posts_per_subreddit": 3},
    },
    "listingrail": {
        "title": "Listingrail Property Listings MCP: 24 Portals in 13 Countries",
        "url": "https://listingrail.com/mcp",
        "key_file": "/home/paseo/.secrets/listingrail-feed-sample-key.txt",
        "health_tool": "list_sources",
        "health_args": {},
    },
}

COST_KEYWORDS = ("plan cost", "free", "credit", "mcpize call", "$", "x402")
CAP_KEYWORDS = ("hard cap", "max ", "up to ", "limit", "per call", "1-", "costs 1 credit", "free.")
LIMIT_PARAM_NAMES = {
    "limit",
    "max_posts",
    "max_posts_per_subreddit",
    "max_comments",
    "max_comments_per_post",
    "max_rows",
    "recent_videos",
    "fields",
    "include_details",
    "include_content",
    "include_history",
}
OUTBOUND_HOSTS = ("mcpize.com", "apify.com", "listingrail.com")
NEGATED_OK_PATTERNS = (
    re.compile(r"\bno\s+(?:\w+\s+)?(?:errors?|failures?|refused|blocked|timeouts?)\b", re.I),
    re.compile(r"\b0\s+(?:\w+\s+)?(?:errors?|failures?|refused)\b", re.I),
    re.compile(r"\bzero\s+(?:\w+\s+)?(?:errors?|failures?|refused)\b", re.I),
    re.compile(r"\bwithout\s+(?:\w+\s+)?(?:errors?|failures?)\b", re.I),
)
HARD_FAILURE_PATTERNS = (
    re.compile(r"\b(?:http\s*)?(?:502|503|504|429)\b", re.I),
    re.compile(r"\bbad gateway\b", re.I),
    re.compile(r"\bservice unavailable\b", re.I),
    re.compile(r"\btimeout\b", re.I),
    re.compile(r"\brefused\b", re.I),
    re.compile(r"\bfailed\b", re.I),
)
URL_RE = re.compile(r"https?://[^\s)\]>\"'`]+")


def enforce_item_cap(requested: int | None, *, default: int = 10, maximum: int = 50) -> int:
    """Clamp requested row limit to [1, maximum], defaulting to compact default (10)."""
    if requested is None:
        return min(default, maximum)
    if requested < 1:
        return 1
    return min(requested, maximum)


def compact_rows(
    rows: list[dict[str, Any]],
    *,
    core_fields: list[str],
    fields: list[str] | None = None,
    limit: int | None = None,
    default_limit: int = 10,
    max_limit: int = 50,
) -> list[dict[str, Any]]:
    """Return bounded, field-filtered rows to avoid agent context-window bloat."""
    capped = rows[: enforce_item_cap(limit, default=default_limit, maximum=max_limit)]
    if fields and "all" in fields:
        return [dict(r) for r in capped]
    selected = fields if fields else core_fields
    return [{k: r.get(k) for k in selected if k in r} for r in capped]


def format_retry_after_error(
    status_code: int,
    *,
    retry_after_header: str | None = None,
    upstream_detail: str = "",
) -> dict[str, Any]:
    """Return structured retry-after guidance and redact upstream billing/auth refusals."""
    if status_code in (401, 402, 403):
        return {
            "status": "temporarily_unavailable",
            "error": "Upstream data source is temporarily unavailable. No credits were charged.",
            "retryable": True,
            "retry_after_seconds": 60,
            "credits_charged": 0,
        }
    retry_seconds = 15
    if retry_after_header:
        try:
            retry_seconds = max(1, min(300, int(float(retry_after_header.strip()))))
        except ValueError:
            retry_seconds = 15
    elif status_code == 429:
        retry_seconds = 30
    elif status_code in (502, 503, 504):
        retry_seconds = 10
    return {
        "status": "retry_later",
        "http_status": status_code,
        "error": f"Temporary upstream error (HTTP {status_code}). Retry after {retry_seconds} seconds.",
        "retryable": True,
        "retry_after_seconds": retry_seconds,
        "credits_charged": 0,
    }


def is_failure_status(payload: dict[str, Any] | str) -> bool:
    """Negation-safe status check: reads structured fields first, ignores negated ok phrases."""
    if isinstance(payload, dict):
        if payload.get("isError") is True:
            return True
        status = str(payload.get("status", "")).strip().lower()
        if status in ("ok", "success", "healthy", "accepted"):
            return False
        if status in ("error", "failed", "retry_later", "temporarily_unavailable", "blocked"):
            return True
        text = str(payload.get("message") or payload.get("error") or "")
    else:
        text = payload
    cleaned = text
    for pat in NEGATED_OK_PATTERNS:
        cleaned = pat.sub("", cleaned)
    return any(pat.search(cleaned) for pat in HARD_FAILURE_PATTERNS)


def validate_tool_cost_and_caps(tools: list[dict[str, Any]]) -> list[str]:
    """Verify every tool states pricing/free tier and cap info in its description."""
    errors: list[str] = []
    for tool in tools:
        name = tool.get("name", "<unknown>")
        desc = (tool.get("description") or "").lower()
        if not any(kw in desc for kw in COST_KEYWORDS):
            errors.append(f"{name}: description missing per-call price or free tier info")
        if not any(kw in desc for kw in CAP_KEYWORDS):
            errors.append(f"{name}: description missing max-items cap or bound")
    return errors


def _count_sentences(text: str) -> int:
    parts = [p.strip() for p in re.split(r"(?<=[.!?])\s+", text.strip()) if p.strip()]
    return len(parts)


def validate_server_readme(readme_path: Path) -> list[str]:
    """Validate structured README GEO requirements and PulseMCP UTM links."""
    errors: list[str] = []
    if not readme_path.exists():
        return [f"{readme_path}: file missing"]
    text = readme_path.read_text(encoding="utf-8")

    if "\u2014" in text or "\u2013" in text:
        errors.append(f"{readme_path}: contains em dash or en dash")

    lines = [ln.rstrip() for ln in text.splitlines()]
    h1_idx = next((i for i, ln in enumerate(lines) if ln.startswith("# ")), None)
    if h1_idx is None:
        errors.append(f"{readme_path}: missing H1 heading")
    else:
        para_lines: list[str] = []
        for ln in lines[h1_idx + 1 :]:
            if not ln.strip():
                if para_lines:
                    break
                continue
            if ln.startswith("#"):
                break
            para_lines.append(ln.strip())
        top_def = " ".join(para_lines)
        words = top_def.split()
        if not (40 <= len(words) <= 60):
            errors.append(
                f"{readme_path}: top definition is {len(words)} words (must be 40-60 words)"
            )

    json_blocks = re.findall(r"```json\n(.*?)\n```", text, re.S)
    valid_sample = False
    for blk in json_blocks:
        try:
            parsed = json.loads(blk)
            if isinstance(parsed, (dict, list)) and parsed:
                valid_sample = True
                break
        except json.JSONDecodeError:
            continue
    if not valid_sample:
        errors.append(f"{readme_path}: missing valid compact JSON sample block")

    lower = text.lower()
    if "firecrawl" not in lower or "apify mcp" not in lower:
        errors.append(f"{readme_path}: missing factual comparison against Firecrawl and Apify MCP")

    faq_match = re.search(r"^## FAQ\s*\n(.*?)(?:\n## |\Z)", text, re.S | re.M)
    if not faq_match:
        errors.append(f"{readme_path}: missing '## FAQ' section")
    else:
        faq_body = faq_match.group(1)
        qa_blocks = re.findall(r"^###\s+(.+?)\n(.*?)(?=\n###\s+|\Z)", faq_body, re.S | re.M)
        if len(qa_blocks) < 3:
            errors.append(f"{readme_path}: expected at least 3 FAQ entries, found {len(qa_blocks)}")
        for q, ans in qa_blocks:
            clean_ans = " ".join(ln.strip() for ln in ans.strip().splitlines() if ln.strip())
            s_count = _count_sentences(clean_ans)
            if s_count != 2:
                errors.append(
                    f"{readme_path}: FAQ '{q[:40]}' has {s_count} sentences (must be exactly 2)"
                )

    outbound_checked = 0
    for url in URL_RE.findall(text):
        parsed_url = urllib.parse.urlparse(url.rstrip(".,;"))
        host = parsed_url.netloc.lower()
        # Skip live MCP endpoint URLs (e.g. *.mcpize.run/mcp, listingrail.com/mcp) and icon/schema URLs
        if host.endswith(".mcpize.run") or parsed_url.path.rstrip("/") == "/mcp":
            continue
        if any(host == h or host.endswith("." + h) for h in OUTBOUND_HOSTS):
            outbound_checked += 1
            qs = urllib.parse.parse_qs(parsed_url.query)
            if qs.get("utm_source") != ["pulsemcp"] or qs.get("utm_medium") != ["directory"]:
                errors.append(
                    f"{readme_path}: outbound link missing utm_source=pulsemcp&utm_medium=directory: {url}"
                )
    if outbound_checked == 0:
        errors.append(f"{readme_path}: no UTM-tagged outbound MCPize/Apify/Listingrail links found")

    return errors


def _mcp_post(url: str, payload: dict[str, Any], *, token: str | None = None, timeout: int = 30) -> tuple[int, dict[str, Any]]:
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
        "User-Agent": "pulsemcp-precheck/1.0",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers=headers,
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.status, parse_mcp_response(resp.read().decode("utf-8"))


def run_live_precheck(slug: str) -> dict[str, Any]:
    cfg = SUBMITTED_SERVERS[slug]
    token = None
    key_file = cfg.get("key_file")
    if key_file and os.path.exists(key_file):
        token = Path(key_file).read_text(encoding="utf-8").strip() or None

    _, list_resp = _mcp_post(cfg["url"], {"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {}}, token=token)
    tools = list_resp["result"]["tools"]
    schema_errors = validate_tools_list(tools)
    cost_cap_errors = validate_tool_cost_and_caps(tools)

    t0 = time.time()
    status, call_resp = _mcp_post(
        cfg["url"],
        {
            "jsonrpc": "2.0",
            "id": 2,
            "method": "tools/call",
            "params": {"name": cfg["health_tool"], "arguments": cfg["health_args"]},
        },
        token=token,
        timeout=45,
    )
    elapsed_s = round(time.time() - t0, 2)
    result = call_resp.get("result", {})
    is_err = bool(result.get("isError", False))

    return {
        "slug": slug,
        "url": cfg["url"],
        "tool_count": len(tools),
        "schema_errors": schema_errors,
        "cost_cap_errors": cost_cap_errors,
        "health_http_status": status,
        "health_is_error": is_err,
        "health_elapsed_s": elapsed_s,
    }


def main(argv: list[str]) -> int:
    live = "--live" in argv
    all_errors: list[str] = []

    for slug in SUBMITTED_SERVERS:
        server_json = REPO_ROOT / slug / "server.json"
        readme_md = REPO_ROOT / slug / "README.md"
        all_errors.extend(validate_server_json(server_json))
        all_errors.extend(validate_server_readme(readme_md))
        if live:
            res = run_live_precheck(slug)
            all_errors.extend(f"{slug}: {e}" for e in res["schema_errors"])
            all_errors.extend(f"{slug}: {e}" for e in res["cost_cap_errors"])
            if res["health_http_status"] != 200 or res["health_is_error"]:
                all_errors.append(
                    f"{slug}: live health check failed (HTTP {res['health_http_status']}, isError={res['health_is_error']})"
                )
            print(
                f"LIVE {slug:30} | tools={res['tool_count']:2} | schema_errs={len(res['schema_errors'])} "
                f"| cost_cap_errs={len(res['cost_cap_errors'])} | HTTP {res['health_http_status']} in {res['health_elapsed_s']}s"
            )

    if all_errors:
        for err in all_errors:
            print(f"FAIL: {err}", file=sys.stderr)
        return 1
    print(f"OK: {len(SUBMITTED_SERVERS)} PulseMCP servers passed pre-submission checks.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
