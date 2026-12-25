"""Live contract tests for MCPize native x402 HTTP 402 challenges."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import rollout_x402 as rx  # noqa: E402

RECIPIENT = "0x1d81B741e44992570671B118cFc03775880D9197"


class X402RolloutContractTests(unittest.TestCase):
    def test_already_enabled_high_demand_servers_return_http_402_base_usdc(self) -> None:
        for slug, tool_name in (
            ("ad-library-intelligence", "search_meta_ads"),
            ("socialblade-creator-stats", "get_top_creators"),
        ):
            res = rx.verify_x402_challenge(
                slug=slug,
                tool_name=tool_name,
                expected_recipient=RECIPIENT,
            )
            self.assertTrue(res["ok"], f"HTTP 402 check failed for {slug}: {res}")
            self.assertEqual(res["status"], 402)
            self.assertEqual(res["network"], "base")
            self.assertEqual(str(res["maxAmountRequired"]), "10000")
            self.assertEqual((res["payTo"] or "").lower(), RECIPIENT.lower())


if __name__ == "__main__":
    unittest.main()
