"""Unit tests for MCPize x402 payment measurement and Base USDC verification."""

from __future__ import annotations

import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import measure_x402_payments as mx  # noqa: E402

RECIPIENT = "0x1d81B741e44992570671B118cFc03775880D9197"
EXTERNAL_PAYER = "0x679ecDA12E6a1f9fbE16Dd91f73C43b86A1F54b2"


def _make_receipt(
    *,
    status: str = "0x1",
    block_hex: str = "0x42c88e1",
    from_addr: str = EXTERNAL_PAYER,
    to_addr: str = RECIPIENT,
    amount_atomic: int = 10_000,
    contract: str = mx.BASE_USDC_CONTRACT,
) -> dict:
    return {
        "status": status,
        "blockNumber": block_hex,
        "logs": [
            {
                "address": contract,
                "topics": [
                    mx.ERC20_TRANSFER_TOPIC,
                    "0x" + from_addr.lower().removeprefix("0x").rjust(64, "0"),
                    "0x" + to_addr.lower().removeprefix("0x").rjust(64, "0"),
                ],
                "data": hex(amount_atomic),
            }
        ],
    }


def _make_row(
    *,
    settled_at: str,
    tx_hash: str,
    payer: str = EXTERNAL_PAYER,
    recipient: str = RECIPIENT,
    amount_atomic: int = 10_000,
    revenue_share_pct: int = 80,
) -> dict:
    return {
        "id": f"row-{tx_hash[:8]}",
        "server_id": mx.DEFAULT_SERVER_ID,
        "tool_name": "get_top_creators",
        "amount_usd": amount_atomic / 1_000_000,
        "amount_atomic": amount_atomic,
        "network": "base",
        "recipient": recipient,
        "payer": payer,
        "settle_tx_hash": tx_hash,
        "settled_at": settled_at,
        "revenue_share_pct": revenue_share_pct,
    }


def test_parse_usdc_transfers_verifies_valid_and_rejects_reverted():
    valid = mx.parse_usdc_transfers(_make_receipt(), expected_recipient=RECIPIENT)
    assert valid["confirmed"] is True
    assert valid["inflow_atomic"] == 10_000
    assert valid["block_number"] == 0x42C88E1

    reverted = mx.parse_usdc_transfers(
        _make_receipt(status="0x0"), expected_recipient=RECIPIENT
    )
    assert reverted["confirmed"] is False
    assert reverted["inflow_atomic"] == 0

    wrong_contract = mx.parse_usdc_transfers(
        _make_receipt(contract="0x0000000000000000000000000000000000000001"),
        expected_recipient=RECIPIENT,
    )
    assert wrong_contract["confirmed"] is False
    assert wrong_contract["inflow_atomic"] == 0


def test_evaluate_payments_excludes_self_payments_and_splits_window():
    rows = [
        _make_row(settled_at="2026-12-13T21:07:23Z", tx_hash="0xaaa1"),
        _make_row(
            settled_at="2026-12-15T21:04:13Z",
            tx_hash="0xself",
            payer=RECIPIENT,
        ),
        _make_row(settled_at="2026-12-23T20:58:15Z", tx_hash="0xpost"),
    ]
    receipts = {
        "0xaaa1": _make_receipt(),
        "0xself": _make_receipt(from_addr=RECIPIENT),
        "0xpost": _make_receipt(),
    }

    report = mx.evaluate_payments(
        rows=rows,
        recipient=RECIPIENT,
        window_start="2026-11-22",
        window_end="2026-12-22",
        receipts_by_hash=receipts,
        wallet_balance_atomic=30_000,
        measured_at="2026-12-25T18:00:00Z",
    )

    assert report["verdict"] == "pass"
    assert report["self_payments_excluded"] == 1
    assert report["window_verified_external_calls"] == 1
    assert report["window_verified_inflow_usd"] == 0.01
    assert report["cumulative_verified_external_calls"] == 2
    assert report["cumulative_verified_inflow_usd"] == 0.02
    assert report["fee_within_20pct_cap"] is True

    md = mx.render_markdown(report)
    assert "**PASS**" in md
    assert "30d window" in md
    assert "post-window" in md


def test_evaluate_payments_kills_when_only_self_payment_or_fee_too_high():
    self_only = mx.evaluate_payments(
        rows=[
            _make_row(
                settled_at="2026-12-13T21:07:23Z",
                tx_hash="0xself",
                payer=RECIPIENT,
            )
        ],
        recipient=RECIPIENT,
        window_start="2026-11-22",
        window_end="2026-12-22",
        receipts_by_hash={"0xself": _make_receipt(from_addr=RECIPIENT)},
        wallet_balance_atomic=10_000,
    )
    assert self_only["verdict"] == "kill"
    assert self_only["window_verified_external_calls"] == 0

    high_fee = mx.evaluate_payments(
        rows=[
            _make_row(
                settled_at="2026-12-13T21:07:23Z",
                tx_hash="0xext1",
                revenue_share_pct=75,
            )
        ],
        recipient=RECIPIENT,
        window_start="2026-11-22",
        window_end="2026-12-22",
        receipts_by_hash={"0xext1": _make_receipt()},
        wallet_balance_atomic=10_000,
    )
    assert high_fee["fee_within_20pct_cap"] is False
    assert high_fee["verdict"] == "kill"


def test_committed_measurement_evidence_matches_pass_criteria():
    evidence_path = (
        REPO_ROOT
        / "socialblade-creator-stats"
        / "evidence"
        / "x402-measurement-2026-12-22.json"
    )
    assert evidence_path.exists(), "Committed x402 measurement JSON must exist"
    data = json.loads(evidence_path.read_text(encoding="utf-8"))
    assert data["server_id"] == mx.DEFAULT_SERVER_ID
    assert data["window_start"] == "2026-11-22"
    assert data["window_end"] == "2026-12-22"
    assert data["self_payments_excluded"] == 0
    assert data["window_verified_external_calls"] >= 5
    assert data["cumulative_verified_external_calls"] >= 6
    assert data["wallet_usdc_balance_atomic"] >= data["cumulative_verified_inflow_atomic"]
    assert data["fee_within_20pct_cap"] is True
    assert data["verdict"] == "pass"
