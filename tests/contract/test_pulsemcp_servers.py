import os
import unittest

from scripts.pulsemcp_precheck import (
    SUBMITTED_SERVERS,
    run_live_precheck,
    validate_tool_cost_and_caps,
)
from scripts.validate_mcp_schemas import fetch_tools_list, validate_tools_list


class PulseMcpLiveContractTests(unittest.TestCase):
    def test_keyless_servers_pass_strict_schema_and_cost_cap_checks(self) -> None:
        for slug in ("socialblade-creator-stats", "listingrail"):
            url = SUBMITTED_SERVERS[slug]["url"]
            tools = fetch_tools_list(url, timeout=20)
            self.assertEqual(validate_tools_list(tools), [], f"Schema errors on {slug}")
            self.assertEqual(validate_tool_cost_and_caps(tools), [], f"Cost/cap errors on {slug}")

    def test_listingrail_list_sources_truth_check(self) -> None:
        res = run_live_precheck("listingrail")
        self.assertEqual(res["health_http_status"], 200)
        self.assertFalse(res["health_is_error"])
        self.assertEqual(res["schema_errors"], [])
        self.assertEqual(res["cost_cap_errors"], [])
        self.assertGreaterEqual(res["tool_count"], 3)

    def test_keyed_servers_live_health_when_keys_present(self) -> None:
        for slug in ("ad-library-intelligence", "socialblade-creator-stats", "reddit-posts-search-comments"):
            key_file = SUBMITTED_SERVERS[slug]["key_file"]
            if not os.path.exists(key_file):
                continue
            res = run_live_precheck(slug)
            self.assertEqual(res["health_http_status"], 200, f"{slug} health failed")
            self.assertFalse(res["health_is_error"], f"{slug} returned isError=True")
            self.assertEqual(res["schema_errors"], [], f"{slug} schema errors")
            self.assertEqual(res["cost_cap_errors"], [], f"{slug} cost/cap errors")


if __name__ == "__main__":
    unittest.main()
