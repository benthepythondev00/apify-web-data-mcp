import json
import re
import unittest
from pathlib import Path
from unittest import mock

from scripts.update_mcpize_listing import patch_free_plan_quota

REPO_ROOT = Path(__file__).resolve().parent.parent
LISTING_JSON = REPO_ROOT / "socialblade-creator-stats" / "mcpize-listing.json"
SERVER_JSON = REPO_ROOT / "socialblade-creator-stats" / "server.json"
LISTING_RESEARCH = REPO_ROOT / "socialblade-creator-stats" / "docs" / "listing-research.md"
LAUNCH_PLAN = REPO_ROOT / "socialblade-creator-stats" / "docs" / "launch-plan.md"
README_MD = REPO_ROOT / "README.md"


class SocialBladeListingSeoTests(unittest.TestCase):
    def setUp(self) -> None:
        self.listing = json.loads(LISTING_JSON.read_text(encoding="utf-8"))

    def test_title_and_seo_title_preserved(self) -> None:
        self.assertEqual(
            self.listing["name"],
            "SocialBlade Creator Stats: Influencer Vetting & Creator Analytics",
        )
        self.assertEqual(
            self.listing["seo_title"],
            "Influencer Vetting MCP: SocialBlade Creator Analytics",
        )

    def test_top_summary_word_count_and_x402_terms(self) -> None:
        first_para = self.listing["long_description"].split("\n\n", 1)[0].strip()
        words = first_para.split()
        self.assertGreaterEqual(len(words), 45, f"Top summary too short ({len(words)} words)")
        self.assertLessEqual(len(words), 60, f"Top summary too long ({len(words)} words)")
        lower = first_para.lower()
        for required in ("x402", "pay per call", "pay-per-call", "$0.01 usdc on base", "free", "20 calls/month", "$9", "$29"):
            self.assertIn(required, lower)

    def test_short_description_and_tags_cover_core_and_x402_terms(self) -> None:
        desc_lower = self.listing["description"].lower()
        for required in ("socialblade", "creator", "influencer", "x402", "pay per call", "pay-per-call", "$0.01 usdc on base", "free 20/mo"):
            self.assertIn(required, desc_lower)
        tags_lower = {t.lower() for t in self.listing["tags"]}
        for required_tag in ("socialblade", "influencer", "x402", "pay per call", "pay-per-call", "usdc", "base"):
            self.assertIn(required_tag, tags_lower)

    def test_free_plan_quota_tightened_to_20_everywhere(self) -> None:
        self.assertEqual(self.listing["free_plan_id"], "9962236e-9c5b-4976-b54b-642c571914cd")
        self.assertEqual(self.listing["free_quota_requests"], 20)
        for field in ("seo_description", "description", "long_description"):
            text = self.listing[field]
            for stale in ("100 calls/month", "Free 100/mo", "100 / month", "Free (100/month)"):
                self.assertNotIn(stale, text, f"Stale 100-call Free quota found in {field}: {stale}")
        self.assertIn("20 / month", self.listing["long_description"])
        self.assertIn("Free (20/month)", self.listing["long_description"])

        server_json = SERVER_JSON.read_text(encoding="utf-8")
        self.assertIn("Free (20/mo)", server_json)
        self.assertNotIn("Free (100/mo)", server_json)

        readme = README_MD.read_text(encoding="utf-8")
        sb_section = readme.split("### [SocialBlade Creator Stats]", 1)[1].split("### [Ad Library Intelligence]", 1)[0]
        self.assertIn("20 calls/month", sb_section)
        self.assertIn("Free (20/month)", sb_section)
        for stale in ("100 calls/month", "Free (100/month)", "Free 100/mo"):
            self.assertNotIn(stale, sb_section, f"Stale Free quota in README SocialBlade section: {stale}")

    def test_patch_free_plan_quota_request_payload(self) -> None:
        captured = {}

        class FakeResp:
            def __enter__(self):
                return self

            def __exit__(self, exc_type, exc, tb):
                return False

            def read(self):
                return json.dumps([{"id": self_id, "name": "Free", "quota_requests": 20}]).encode("utf-8")

        self_id = self.listing["free_plan_id"]

        def fake_urlopen(req, timeout=20):
            captured["url"] = req.full_url
            captured["method"] = req.get_method()
            captured["body"] = json.loads(req.data.decode("utf-8"))
            return FakeResp()

        with mock.patch("scripts.update_mcpize_listing.urllib.request.urlopen", side_effect=fake_urlopen):
            res = patch_free_plan_quota(
                self.listing,
                {"anon": "anon-key", "access_token": "tok"},
            )
        self.assertEqual(res["quota_requests"], 20)
        self.assertEqual(captured["method"], "PATCH")
        self.assertIn(f"id=eq.{self_id}", captured["url"])
        self.assertIn(f"server_id=eq.{self.listing['server_id']}", captured["url"])
        self.assertEqual(captured["body"], {"quota_requests": 20})

        with self.assertRaises(ValueError):
            patch_free_plan_quota(
                {**self.listing, "free_quota_requests": 0},
                {"anon": "anon-key", "access_token": "tok"},
            )

    def test_four_geo_faq_questions_present_in_listing_and_readme(self) -> None:
        expected_questions = [
            "How can an AI agent pull SocialBlade creator stats without an API key?",
            "How much does each x402 tool call cost?",
            "How does this compare to the SocialBlade Business API or HypeAuditor?",
            "What if a creator is untracked or Instagram history is requested?",
        ]
        long_desc = self.listing["long_description"]
        readme = README_MD.read_text(encoding="utf-8")
        for q in expected_questions:
            self.assertIn(q, long_desc, f"Missing FAQ in mcpize-listing.json: {q}")
            self.assertIn(q, readme, f"Missing FAQ in README.md: {q}")

    def test_no_em_or_en_dashes_in_listing_copy(self) -> None:
        for field in ("description", "seo_description", "long_description"):
            text = self.listing[field]
            self.assertNotIn("\u2014", text, f"Em dash found in {field}")
            self.assertNotIn("\u2013", text, f"En dash found in {field}")

    def test_listing_research_and_launch_plan_exist(self) -> None:
        research = LISTING_RESEARCH.read_text(encoding="utf-8")
        for heading in ("## Search terms", "## Rivals", "## Applied", "## Feature baseline", "## AI search (GEO/AEO)", "## Rank after live"):
            self.assertIn(heading, research)
        plan = LAUNCH_PLAN.read_text(encoding="utf-8")
        for heading in ("## Day 1", "## Day 2-3", "## Day 4-7", "## Measure"):
            self.assertIn(heading, plan)

    def test_sample_output_is_the_live_compact_record(self) -> None:
        """The sample must be the compact keys the deployed gateway returns, not the pre-2026-11-27 full record."""
        compact = {"input", "status", "reason", "platform", "username", "display_name", "profile_url",
                   "audience_count", "audience_gain_7d", "audience_gain_30d", "audience_spike_dates", "spike_summary"}
        long_desc = self.listing["long_description"]
        block = re.search(r"```json\n(.*?)\n```", long_desc, re.S)
        self.assertIsNotNone(block, "no JSON sample block in the long description")
        rows = json.loads(block.group(1))
        self.assertEqual(len(rows), 1)
        self.assertEqual(set(rows[0]), compact)
        self.assertIn('fields: ["all"]', long_desc, "the full-record call must be documented next to the compact sample")

    def test_verified_glama_connector_block_present(self) -> None:
        self.assertIn("glama.ai/mcp/connectors/io.github.benthepythondev00/socialblade-creator-stats",
                      self.listing["long_description"])


if __name__ == "__main__":
    unittest.main()
