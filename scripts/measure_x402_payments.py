#!/usr/bin/env python3
"""Measure paid MCPize x402 calls and verify Base USDC inflows on-chain.

Reads MCPize auth from /home/paseo/.secrets/mcpize-dev-session.json (never prints
tokens), queries be.mcpize.com/rest/v1/x402_payments for a server_id, excludes any
self-payments, verifies each settle_tx_hash and recipient Base USDC balance via
Base mainnet JSON-RPC, and outputs structured JSON and/or Markdown reports.
"""

from __future__ import annotations

import argparse
import json
import sys
import time
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable

DEFAULT_SERVER_ID = "800da252-caf8-4dff-ad05-5ea9848a2e7b"
DEFAULT_SERVER_SLUG = "socialblade-creator-stats"
DEFAULT_SESSION_PATH = Path("/home/paseo/.secrets/mcpize-dev-session.json")
DEFAULT_WALLET_PATH = Path("/home/paseo/.secrets/apihub-wallet.txt")
BASE_RPC_URL = "https://mainnet.base.org"
BASE_USDC_CONTRACT = "0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913"
ERC20_TRANSFER_TOPIC = (
    "0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef"
)
USDC_DECIMALS = 1_000_000


def load_session(path: Path) -> dict[str, Any]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if data.get("expires_at", 0) < int(time.time()) + 60 and data.get("refresh_token"):
        req = urllib.request.Request(
            "https://be.mcpize.com/auth/v1/token?grant_type=refresh_token",
            data=json.dumps({"refresh_token": data["refresh_token"]}).encode("utf-8"),
            headers={
                "apikey": data["anon"],
                "Content-Type": "application/json",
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


def fetch_x402_payments(
    server_id: str | None,
    session: dict[str, Any],
) -> list[dict[str, Any]]:
    query = "select=*&order=settled_at.asc&limit=1000"
    if server_id:
        query = f"server_id=eq.{urllib.parse.quote(server_id)}&" + query
    url = f"https://be.mcpize.com/rest/v1/x402_payments?{query}"
    req = urllib.request.Request(
        url,
        headers={
            "apikey": session["anon"],
            "Authorization": f"Bearer {session['access_token']}",
            "Accept": "application/json",
            "User-Agent": "mcpize-x402-measure/1.0",
        },
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def base_rpc_call(
    method: str,
    params: list[Any],
    rpc_url: str = BASE_RPC_URL,
) -> Any:
    req = urllib.request.Request(
        rpc_url,
        data=json.dumps(
            {"jsonrpc": "2.0", "id": 1, "method": method, "params": params}
        ).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "User-Agent": "mcpize-x402-measure/1.0",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        payload = json.loads(resp.read().decode("utf-8"))
    if "error" in payload and payload["error"]:
        raise RuntimeError(f"Base RPC error: {payload['error']}")
    return payload.get("result")


def parse_usdc_transfers(
    receipt: dict[str, Any] | None,
    expected_recipient: str,
    usdc_contract: str = BASE_USDC_CONTRACT,
) -> dict[str, Any]:
    """Extract verified Base USDC ERC-20 Transfer events to expected_recipient."""
    if not receipt:
        return {"confirmed": False, "block_number": None, "inflow_atomic": 0, "transfers": []}

    status_raw = receipt.get("status", "0x0")
    status = int(status_raw, 16) if isinstance(status_raw, str) else int(status_raw)
    block_raw = receipt.get("blockNumber")
    block_number = (
        int(block_raw, 16)
        if isinstance(block_raw, str) and block_raw.startswith("0x")
        else (int(block_raw) if block_raw is not None else None)
    )
    if status != 1:
        return {
            "confirmed": False,
            "block_number": block_number,
            "inflow_atomic": 0,
            "transfers": [],
        }

    transfers: list[dict[str, Any]] = []
    inflow_atomic = 0
    for log in receipt.get("logs", []):
        topics = log.get("topics") or []
        if (
            (log.get("address") or "").lower() == usdc_contract.lower()
            and len(topics) >= 3
            and topics[0].lower() == ERC20_TRANSFER_TOPIC
        ):
            from_addr = "0x" + topics[1][-40:].lower()
            to_addr = "0x" + topics[2][-40:].lower()
            amount_atomic = int(log.get("data", "0x0"), 16)
            transfers.append(
                {
                    "from": from_addr,
                    "to": to_addr,
                    "amount_atomic": amount_atomic,
                    "amount_usd": round(amount_atomic / USDC_DECIMALS, 6),
                }
            )
            if to_addr == expected_recipient.lower():
                inflow_atomic += amount_atomic

    return {
        "confirmed": inflow_atomic > 0,
        "block_number": block_number,
        "inflow_atomic": inflow_atomic,
        "transfers": transfers,
    }


def fetch_usdc_balance_atomic(
    recipient: str,
    rpc_fn: Callable[[str, list[Any]], Any] = base_rpc_call,
    usdc_contract: str = BASE_USDC_CONTRACT,
) -> int:
    call_data = "0x70a08231" + recipient.lower().removeprefix("0x").rjust(64, "0")
    result_hex = rpc_fn("eth_call", [{"to": usdc_contract, "data": call_data}, "latest"])
    return int(result_hex, 16)


def _date_ymd(iso_ts: str) -> str:
    return iso_ts[:10]


def evaluate_payments(
    rows: list[dict[str, Any]],
    recipient: str,
    window_start: str,
    window_end: str,
    receipts_by_hash: dict[str, dict[str, Any] | None],
    wallet_balance_atomic: int,
    excluded_payers: set[str] | None = None,
    server_id: str = DEFAULT_SERVER_ID,
    server_slug: str = DEFAULT_SERVER_SLUG,
    measured_at: str | None = None,
) -> dict[str, Any]:
    """Evaluate x402 payment rows against the 30-day test pass/kill criteria."""
    excluded = {recipient.lower()} | {a.lower() for a in (excluded_payers or set())}
    measured_ts = measured_at or datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    enriched: list[dict[str, Any]] = []
    window_verified_external: list[dict[str, Any]] = []
    all_verified_external: list[dict[str, Any]] = []
    self_payment_count = 0
    max_fee_pct = 0.0

    for row in rows:
        payer = (row.get("payer") or "").lower()
        row_recipient = (row.get("recipient") or "").lower()
        tx_hash = row.get("settle_tx_hash") or ""
        settled_at = row.get("settled_at") or row.get("created_at") or ""
        settled_date = _date_ymd(settled_at)
        in_window = bool(settled_date) and (window_start <= settled_date <= window_end)
        is_self = payer in excluded or not payer
        if is_self:
            self_payment_count += 1

        rev_share = float(row.get("revenue_share_pct", 80))
        fee_pct = round(100.0 - rev_share, 2)
        if fee_pct > max_fee_pct:
            max_fee_pct = fee_pct

        onchain = parse_usdc_transfers(
            receipts_by_hash.get(tx_hash),
            expected_recipient=recipient,
        )
        expected_atomic = int(row.get("amount_atomic", 0))
        recipient_matches = row_recipient == recipient.lower()
        onchain_verified = (
            onchain["confirmed"]
            and recipient_matches
            and onchain["inflow_atomic"] >= expected_atomic
            and expected_atomic > 0
        )

        entry = {
            "id": row.get("id"),
            "tool_name": row.get("tool_name"),
            "settled_at": settled_at,
            "settled_date": settled_date,
            "in_window": in_window,
            "amount_atomic": expected_atomic,
            "amount_usd": round(expected_atomic / USDC_DECIMALS, 6),
            "revenue_share_pct": rev_share,
            "platform_fee_pct": fee_pct,
            "payer": row.get("payer"),
            "recipient": row.get("recipient"),
            "is_self_payment": is_self,
            "settle_tx_hash": tx_hash,
            "block_number": onchain["block_number"],
            "onchain_inflow_atomic": onchain["inflow_atomic"],
            "onchain_verified": onchain_verified,
        }
        enriched.append(entry)

        if not is_self and onchain_verified:
            all_verified_external.append(entry)
            if in_window:
                window_verified_external.append(entry)

    window_calls = len(window_verified_external)
    total_calls = len(all_verified_external)
    window_inflow_atomic = sum(e["onchain_inflow_atomic"] for e in window_verified_external)
    total_inflow_atomic = sum(e["onchain_inflow_atomic"] for e in all_verified_external)
    fee_within_cap = max_fee_pct <= 20.0
    verdict = "pass" if (window_calls >= 1 and fee_within_cap) else "kill"

    return {
        "server_id": server_id,
        "server_slug": server_slug,
        "measured_at": measured_ts,
        "window_start": window_start,
        "window_end": window_end,
        "baseline_rows": 0,
        "recipient": recipient,
        "wallet_usdc_balance_atomic": wallet_balance_atomic,
        "wallet_usdc_balance_usd": round(wallet_balance_atomic / USDC_DECIMALS, 6),
        "total_rows_returned": len(rows),
        "self_payments_excluded": self_payment_count,
        "window_verified_external_calls": window_calls,
        "window_verified_inflow_atomic": window_inflow_atomic,
        "window_verified_inflow_usd": round(window_inflow_atomic / USDC_DECIMALS, 6),
        "cumulative_verified_external_calls": total_calls,
        "cumulative_verified_inflow_atomic": total_inflow_atomic,
        "cumulative_verified_inflow_usd": round(total_inflow_atomic / USDC_DECIMALS, 6),
        "max_platform_fee_pct": max_fee_pct,
        "fee_within_20pct_cap": fee_within_cap,
        "verdict": verdict,
        "payments": enriched,
    }


def render_markdown(report: dict[str, Any]) -> str:
    lines = [
        f"# x402 30-Day Measurement: `{report['server_slug']}`",
        "",
        f"- **Measured at:** {report['measured_at']}",
        f"- **Server ID:** `{report['server_id']}`",
        f"- **Test window:** {report['window_start']} to {report['window_end']} (baseline: {report['baseline_rows']} rows)",
        f"- **Verdict:** **{report['verdict'].upper()}**",
        f"- **Paid external calls in 30-day window ({report['window_start']}..{report['window_end']}):** "
        f"{report['window_verified_external_calls']} (${report['window_verified_inflow_usd']:.2f} USDC verified on Base)",
        f"- **Cumulative paid external calls (through {report['measured_at'][:10]}):** "
        f"{report['cumulative_verified_external_calls']} (${report['cumulative_verified_inflow_usd']:.2f} USDC verified on Base)",
        f"- **Self-payments excluded:** {report['self_payments_excluded']}",
        f"- **Platform fee:** {report['max_platform_fee_pct']:.0f}% (revenue_share_pct: {100 - report['max_platform_fee_pct']:.0f}%, within <=20% gate: {report['fee_within_20pct_cap']})",
        f"- **Recipient Base USDC wallet (`{report['recipient']}`):** "
        f"`{report['wallet_usdc_balance_atomic']}` atomic (${report['wallet_usdc_balance_usd']:.6f} USDC)",
        "",
        "## Verified on-chain x402 settlements (Base mainnet)",
        "",
        "| Date (UTC) | Window | Tool | Amount (USDC) | Payer | Block | Tx Hash | Verified |",
        "| --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for p in report["payments"]:
        win_label = "30d window" if p["in_window"] else "post-window"
        tx_short = f"`{p['settle_tx_hash'][:14]}...`" if p["settle_tx_hash"] else "-"
        payer_short = f"`{p['payer']}`" if p["payer"] else "-"
        lines.append(
            f"| {p['settled_at']} | {win_label} | `{p['tool_name']}` | "
            f"${p['amount_usd']:.2f} | {payer_short} | {p['block_number']} | {tx_short} | "
            f"{'yes' if p['onchain_verified'] and not p['is_self_payment'] else 'no'} |"
        )
    lines.extend(
        [
            "",
            "## Source endpoints verified",
            "",
            f"- MCPize REST: `https://be.mcpize.com/rest/v1/x402_payments?server_id=eq.{report['server_id']}`",
            f"- Base RPC: `{BASE_RPC_URL}` (`eth_getTransactionReceipt` + `eth_call` `balanceOf` on USDC `{BASE_USDC_CONTRACT}`)",
            "",
        ]
    )
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Measure MCPize x402 paid calls and verify Base USDC inflows.")
    parser.add_argument("--server-id", default=DEFAULT_SERVER_ID)
    parser.add_argument("--server-slug", default=DEFAULT_SERVER_SLUG)
    parser.add_argument(
        "--all-servers",
        action="store_true",
        help="Measure x402_payments across all servers owned by the session (no server_id filter).",
    )
    parser.add_argument("--window-start", default="2026-11-22")
    parser.add_argument("--window-end", default="2026-12-22")
    parser.add_argument("--session", type=Path, default=DEFAULT_SESSION_PATH)
    parser.add_argument("--wallet-file", type=Path, default=DEFAULT_WALLET_PATH)
    parser.add_argument("--output-json", type=Path, default=None)
    parser.add_argument("--output-md", type=Path, default=None)
    args = parser.parse_args(argv)

    recipient = args.wallet_file.read_text(encoding="utf-8").strip().splitlines()[0].strip()
    session = load_session(args.session)
    target_server_id = None if args.all_servers else args.server_id
    target_slug = "all-mcpize-servers" if args.all_servers else args.server_slug
    rows = fetch_x402_payments(target_server_id, session)

    receipts_by_hash: dict[str, dict[str, Any] | None] = {}
    for row in rows:
        tx_hash = row.get("settle_tx_hash")
        if tx_hash and tx_hash not in receipts_by_hash:
            receipts_by_hash[tx_hash] = base_rpc_call("eth_getTransactionReceipt", [tx_hash])

    balance_atomic = fetch_usdc_balance_atomic(recipient)
    report = evaluate_payments(
        rows=rows,
        recipient=recipient,
        window_start=args.window_start,
        window_end=args.window_end,
        receipts_by_hash=receipts_by_hash,
        wallet_balance_atomic=balance_atomic,
        server_id=target_server_id or "all",
        server_slug=target_slug,
    )

    if args.output_json:
        args.output_json.parent.mkdir(parents=True, exist_ok=True)
        args.output_json.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    if args.output_md:
        args.output_md.parent.mkdir(parents=True, exist_ok=True)
        args.output_md.write_text(render_markdown(report), encoding="utf-8")

    print(
        json.dumps(
            {
                "server_slug": report["server_slug"],
                "verdict": report["verdict"],
                "window_verified_external_calls": report["window_verified_external_calls"],
                "cumulative_verified_external_calls": report["cumulative_verified_external_calls"],
                "wallet_usdc_balance_usd": report["wallet_usdc_balance_usd"],
                "self_payments_excluded": report["self_payments_excluded"],
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
