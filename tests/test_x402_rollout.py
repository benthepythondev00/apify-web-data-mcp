"""Unit tests for MCPize native x402 rollout and HTTP 402 verification."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import rollout_x402 as rx  # noqa: E402

RECIPIENT = "0x1d81B741e44992570671B118cFc03775880D9197"


def test_sort_rollout_servers_puts_priority_and_high_subs_first():
    servers = [
        {"slug": "zeta-unlisted", "subscribers_count": 0, "listed": False},
        {"slug": "alpha-listed", "subscribers_count": 3, "listed": True},
        {"slug": "jobs-data-intelligence", "subscribers_count": 1, "listed": True},
        {"slug": "reddit-posts-search-comments", "subscribers_count": 1, "listed": True},
        {"slug": "beta-unlisted", "subscribers_count": 1, "listed": False},
        {"slug": "ad-library-intelligence", "subscribers_count": 2, "listed": True},
    ]
    ordered = [s["slug"] for s in rx.sort_rollout_servers(servers)]
    assert ordered == [
        "ad-library-intelligence",
        "reddit-posts-search-comments",
        "jobs-data-intelligence",
        "alpha-listed",
        "beta-unlisted",
        "zeta-unlisted",
    ]


def test_build_upstream_mcp_url_avoids_duplicate_mcp_suffix():
    assert (
        rx.build_upstream_mcp_url("https://alerts.listingrail.com/mcp", "/mcp")
        == "https://alerts.listingrail.com/mcp"
    )
    assert (
        rx.build_upstream_mcp_url("https://mcp-reddit-1.45-81-7-108.nip.io", "/mcp")
        == "https://mcp-reddit-1.45-81-7-108.nip.io/mcp"
    )
    assert (
        rx.build_upstream_mcp_url("https://example.com/", "mcp")
        == "https://example.com/mcp"
    )
    assert rx.build_upstream_mcp_url(None, "/mcp") is None


def test_build_x402_pricing_dedupes_tools_and_compacts_descriptions():
    long_desc = "Word " * 80
    tools = [
        {"name": "search_reddit", "description": long_desc},
        {"name": "search_reddit", "description": "duplicate"},
        {"name": "get_post_comments", "description": ""},
    ]
    pricing = rx.build_x402_pricing(tools, recipient=RECIPIENT)
    assert pricing["protocol"] == "x402"
    assert pricing["network"] == "base"
    assert pricing["asset"] == "usdc"
    assert pricing["recipient"] == RECIPIENT
    assert len(pricing["tools"]) == 2
    assert pricing["tools"][0]["name"] == "search_reddit"
    assert pricing["tools"][0]["price"] == "0.01"
    assert len(pricing["tools"][0]["description"]) <= rx.MAX_TOOL_DESC_LEN
    assert pricing["tools"][1]["description"] == "Call get_post_comments."


def test_build_x402_pricing_rejects_empty_tools_or_bad_wallet():
    with pytest.raises(ValueError):
        rx.build_x402_pricing([], recipient=RECIPIENT)
    with pytest.raises(ValueError):
        rx.build_x402_pricing([{"name": "t1"}], recipient="not-an-address")


def test_validate_402_payload_passes_valid_and_rejects_mismatch():
    good_raw = json.dumps(
        {
            "x402Version": 1,
            "accepts": [
                {
                    "scheme": "exact",
                    "network": "base",
                    "maxAmountRequired": "10000",
                    "asset": rx.BASE_USDC_CONTRACT,
                    "payTo": RECIPIENT,
                }
            ],
        }
    )
    res = rx.validate_402_payload(
        raw=good_raw,
        tool_name="search_reddit",
        expected_recipient=RECIPIENT,
    )
    assert res["ok"] is True
    assert res["status"] == 402

    wrong_wallet_raw = good_raw.replace(
        RECIPIENT, "0x0000000000000000000000000000000000000001"
    )
    bad = rx.validate_402_payload(
        raw=wrong_wallet_raw,
        tool_name="search_reddit",
        expected_recipient=RECIPIENT,
    )
    assert bad["ok"] is False
    assert "payTo" in (bad["error"] or "")

    wrong_price_raw = good_raw.replace('"10000"', '"50000"')
    bad_price = rx.validate_402_payload(
        raw=wrong_price_raw,
        tool_name="search_reddit",
        expected_recipient=RECIPIENT,
    )
    assert bad_price["ok"] is False
    assert "maxAmountRequired" in (bad_price["error"] or "")


def test_has_x402_enabled_and_markdown_render():
    assert rx.has_x402_enabled({"pricing": {"protocol": "x402"}}) is True
    assert rx.has_x402_enabled({"pricing": None}) is False
    assert rx.has_x402_enabled({"pricing": {"protocol": "stripe"}}) is False

    report = {
        "timestamp": "2026-12-25T18:50:00Z",
        "mode": "apply",
        "recipient": RECIPIENT,
        "price_usdc": "0.01",
        "summary": {
            "active_total": 53,
            "already_enabled": 5,
            "targeted": 48,
            "patched": 48,
            "checked_402": 53,
            "verified_402": 53,
            "subscriptions_preserved": True,
            "errors": 0,
        },
        "servers": [
            {
                "slug": "reddit-posts-search-comments",
                "action": "patched",
                "subscribers_count": 1,
                "listed": True,
                "tool_count": 9,
                "sample_tool": "get_subreddit_posts",
                "subscription_preserved": True,
                "verify_402": {"ok": True, "status": 402},
            }
        ],
    }
    md = rx.render_rollout_markdown(report)
    assert "PASS (402)" in md
    assert "reddit-posts-search-comments" in md
    assert "53/53" in md
