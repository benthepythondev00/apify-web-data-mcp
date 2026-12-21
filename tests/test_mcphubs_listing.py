import json
import re
import struct
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
KIT_JSON = REPO_ROOT / "socialblade-creator-stats" / "mcphubs" / "kit.json"
ICON = REPO_ROOT / "socialblade-creator-stats" / "icon.png"
RESEARCH = REPO_ROOT / "socialblade-creator-stats" / "mcphubs" / "docs" / "listing-research.md"
PLAN = REPO_ROOT / "socialblade-creator-stats" / "mcphubs" / "docs" / "launch-plan.md"
SUBMISSION = REPO_ROOT / "socialblade-creator-stats" / "mcphubs" / "docs" / "submission.md"
FORBIDDEN_DASHES = ("\u2014", "\u2013")
AI_TELL = re.compile(r"\b(?:delve|tapestry|seamless|unleash|unlock|empower|game[- ]chang\w*|revolutioniz\w*)\b", re.I)


class McpHubsListingKitTests(unittest.TestCase):
    def setUp(self) -> None:
        self.kit = json.loads(KIT_JSON.read_text(encoding="utf-8"))

    def test_staged_kit_has_required_form_fields(self) -> None:
        self.assertEqual(self.kit["store"], "mcphubs")
        self.assertEqual(self.kit["storeKey"], "mcphubs-socialblade-creator-stats")
        self.assertEqual(self.kit["status"], "staged")
        self.assertIsNone(self.kit["publicUrl"])
        self.assertEqual(self.kit["submissionType"], "MCP Server")
        self.assertEqual(self.kit["name"], "SocialBlade Creator Stats")
        self.assertTrue(self.kit["longDescription"].strip())
        self.assertTrue(self.kit["instructions"].strip())
        self.assertGreaterEqual(len(self.kit["useCases"]), 3)
        self.assertTrue(all(str(u).strip() for u in self.kit["useCases"]))

    def test_short_description_within_mcphubs_150_char_limit(self) -> None:
        desc = self.kit["shortDescription"]
        self.assertGreater(len(desc), 30)
        self.assertLessEqual(len(desc), 150, f"shortDescription is {len(desc)} chars")
        for term in ("SocialBlade", "YouTube", "TikTok", "Instagram", "Twitch"):
            self.assertIn(term, desc)

    def test_tags_website_and_repository_urls(self) -> None:
        tags = [t.lower() for t in self.kit["tags"]]
        self.assertGreaterEqual(len(tags), 1)
        self.assertEqual(len(tags), len(set(tags)))
        for required in ("socialblade", "youtube", "tiktok", "instagram", "twitch"):
            self.assertIn(required, tags)
        self.assertEqual(
            self.kit["websiteUrl"],
            "https://mcpize.com/mcp/socialblade-creator-stats?utm_source=mcphubs&utm_medium=directory",
        )
        self.assertEqual(
            self.kit["repositoryUrl"],
            "https://github.com/benthepythondev00/socialblade-creator-stats",
        )
        self.assertEqual(self.kit["remoteEndpoint"], "https://socialblade-creator-stats.mcpize.run/mcp")

    def test_icon_is_512_png_under_2mb(self) -> None:
        raw = ICON.read_bytes()
        self.assertLessEqual(len(raw), 2 * 1024 * 1024)
        self.assertEqual(raw[:8], b"\x89PNG\r\n\x1a\n")
        width, height = struct.unpack(">II", raw[16:24])
        self.assertEqual((width, height), (512, 512))
        self.assertEqual(self.kit["logoPath"], "socialblade-creator-stats/icon.png")

    def test_copy_has_pricing_coverage_limits_and_no_ai_tells(self) -> None:
        blob = json.dumps(self.kit, ensure_ascii=False)
        for dash in FORBIDDEN_DASHES:
            self.assertNotIn(dash, blob)
        self.assertIsNone(AI_TELL.search(blob))
        low = blob.lower()
        for fact in ("free 50 calls/month", "pro $9", "business $29", "$0.01 usdc on base", "x402",
                     "18 read-only tools", "instagram", "not_tracked", "bad_link"):
            self.assertIn(fact, low)
        self.assertIn("tools/list", self.kit["instructions"])
        self.assertIn("get_creator_stats", self.kit["instructions"])

    def test_listing_research_records_mcphubs_rivals_and_baseline(self) -> None:
        research = RESEARCH.read_text(encoding="utf-8")
        for heading in ("## Search terms", "## Rivals", "## Applied", "## Feature baseline",
                        "## AI search (GEO/AEO)", "## Rank after live"):
            self.assertIn(heading, research)
        self.assertIn("Store: MCPHubs", research)
        self.assertIn("not found of 3867", research)
        rivals = re.findall(r"^- \[[^\]]+\]\((https://www\.mcphubs\.ai/servers/[0-9a-f-]+)\)", research, re.M)
        self.assertGreaterEqual(len(set(rivals)), 3, "expected 3+ MCPHubs rival listing URLs")
        baseline = re.findall(r"^- (.+): baseline .*; ours: yes, tested by .+$", research, re.M)
        self.assertGreaterEqual(len(baseline), 3)
        self.assertIn("differentiator", research)

    def test_launch_plan_and_submission_doc_keep_pending_and_public_separate(self) -> None:
        plan = PLAN.read_text(encoding="utf-8")
        for heading in ("## Day 1", "## Day 2-3", "## Day 4-7", "## Measure"):
            self.assertIn(heading, plan)
        submission = SUBMISSION.read_text(encoding="utf-8")
        self.assertIn("staged", submission.lower())
        self.assertIn("web_mcphubs_ai", submission)
        self.assertIn("pending", submission.lower())
        self.assertIn("verified public", submission.lower())
        for dash in FORBIDDEN_DASHES:
            for path in (RESEARCH, PLAN, SUBMISSION):
                self.assertNotIn(dash, path.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
