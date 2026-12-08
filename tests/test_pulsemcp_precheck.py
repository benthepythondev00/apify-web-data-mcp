import json
import tempfile
import unittest
from pathlib import Path

from scripts.pulsemcp_precheck import (
    REPO_ROOT,
    SUBMITTED_SERVERS,
    compact_rows,
    enforce_item_cap,
    format_retry_after_error,
    is_failure_status,
    validate_server_readme,
    validate_tool_cost_and_caps,
)


class PulseMcpPrecheckUnitTests(unittest.TestCase):
    def test_enforce_item_cap_bounds(self) -> None:
        self.assertEqual(enforce_item_cap(None), 10)
        self.assertEqual(enforce_item_cap(0), 1)
        self.assertEqual(enforce_item_cap(-5), 1)
        self.assertEqual(enforce_item_cap(25, maximum=50), 25)
        self.assertEqual(enforce_item_cap(999, maximum=50), 50)

    def test_compact_rows_defaults_to_top_10_and_core_fields(self) -> None:
        rows = [
            {"id": i, "title": f"Row {i}", "score": i * 10, "raw_html": "x" * 500}
            for i in range(25)
        ]
        out = compact_rows(rows, core_fields=["id", "title"])
        self.assertEqual(len(out), 10)
        self.assertEqual(set(out[0].keys()), {"id", "title"})
        self.assertEqual(out[0]["id"], 0)
        self.assertEqual(out[9]["id"], 9)

        custom = compact_rows(rows, core_fields=["id"], fields=["id", "score"], limit=3)
        self.assertEqual(len(custom), 3)
        self.assertEqual(set(custom[0].keys()), {"id", "score"})

        full = compact_rows(rows, core_fields=["id"], fields=["all"], limit=2)
        self.assertEqual(len(full), 2)
        self.assertIn("raw_html", full[0])

    def test_retry_after_redacts_upstream_account_billing_refusals(self) -> None:
        for code in (401, 402, 403):
            res = format_retry_after_error(
                code,
                upstream_detail="Apify monthly limit $50 exceeded at https://console.apify.com/billing token=secret123",
            )
            self.assertEqual(res["status"], "temporarily_unavailable")
            self.assertEqual(res["credits_charged"], 0)
            self.assertTrue(res["retryable"])
            self.assertGreater(res["retry_after_seconds"], 0)
            blob = json.dumps(res).lower()
            for leaked in ("apify", "monthly limit", "console.", "billing", "secret123"):
                self.assertNotIn(leaked, blob)

    def test_retry_after_guidance_for_502_and_429(self) -> None:
        r502 = format_retry_after_error(502)
        self.assertEqual(r502["status"], "retry_later")
        self.assertEqual(r502["http_status"], 502)
        self.assertEqual(r502["retry_after_seconds"], 10)
        self.assertEqual(r502["credits_charged"], 0)

        r429 = format_retry_after_error(429, retry_after_header="45")
        self.assertEqual(r429["retry_after_seconds"], 45)
        self.assertEqual(r429["http_status"], 429)

    def test_negation_safe_status_matching(self) -> None:
        self.assertFalse(is_failure_status({"status": "ok", "message": "0 errors, no refused recipients"}))
        self.assertFalse(is_failure_status("accepted for delivery, no recipients refused"))
        self.assertFalse(is_failure_status("completed with 0 errors and no failures"))
        self.assertTrue(is_failure_status({"status": "error", "message": "ok"}))
        self.assertTrue(is_failure_status({"isError": True, "status": "ok"}))
        self.assertTrue(is_failure_status("HTTP 502 Bad Gateway from upstream"))
        self.assertTrue(is_failure_status("request failed with timeout"))

    def test_validate_tool_cost_and_caps(self) -> None:
        good = [
            {
                "name": "search_meta_ads",
                "description": "Search Meta ads. Plan cost: 1 MCPize call (Free 100/mo). Hard cap: max 50 ads per call.",
            }
        ]
        self.assertEqual(validate_tool_cost_and_caps(good), [])

        bad = [{"name": "uncapped_crawl", "description": "Crawl the entire website."}]
        errs = validate_tool_cost_and_caps(bad)
        self.assertEqual(len(errs), 2)

    def test_all_four_submitted_readmes_pass_geo_and_utm_checks(self) -> None:
        for slug in SUBMITTED_SERVERS:
            readme = REPO_ROOT / slug / "README.md"
            errors = validate_server_readme(readme)
            self.assertEqual(errors, [], f"README errors in {slug}: {errors}")

    def test_readme_validator_rejects_bad_utm_and_em_dash(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "README.md"
            p.write_text(
                "# Demo\n\nShort text — with em dash.\n\n[Link](https://mcpize.com/mcp/demo)\n",
                encoding="utf-8",
            )
            errs = validate_server_readme(p)
            self.assertTrue(any("em dash" in e for e in errs), errs)
            self.assertTrue(any("must be 40-60 words" in e for e in errs), errs)
            self.assertTrue(any("utm_source=pulsemcp" in e for e in errs), errs)

    def test_submission_payloads_and_listing_research_exist(self) -> None:
        payloads = json.loads(
            (REPO_ROOT / "docs" / "pulsemcp" / "submission-payloads.json").read_text(encoding="utf-8")
        )
        self.assertEqual(payloads["submit_url"], "https://www.pulsemcp.com/submit")
        slugs = {item["slug"] for item in payloads["submissions"]}
        self.assertEqual(slugs, set(SUBMITTED_SERVERS.keys()))
        for item in payloads["submissions"]:
            self.assertIn("utm_source=pulsemcp&utm_medium=directory", item["website_url"])
            self.assertTrue(item["github_url"].startswith("https://github.com/benthepythondev00/apify-web-data-mcp/"))

        research = (REPO_ROOT / "docs" / "pulsemcp" / "listing-research.md").read_text(encoding="utf-8")
        for heading in ("## Search terms", "## Rivals", "## Applied", "## Feature baseline", "## AI search (GEO/AEO)", "## Rank after live"):
            self.assertIn(heading, research)

        launch = (REPO_ROOT / "docs" / "pulsemcp" / "launch-plan.md").read_text(encoding="utf-8")
        for heading in ("## Day 1", "## Day 2-3", "## Day 4-7", "## Measure"):
            self.assertIn(heading, launch)


if __name__ == "__main__":
    unittest.main()
