import json
import re
import struct
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
KIT_JSON = REPO_ROOT / "socialblade-creator-stats" / "allmcps" / "kit.json"
ICON = REPO_ROOT / "socialblade-creator-stats" / "icon.png"
RESEARCH = REPO_ROOT / "socialblade-creator-stats" / "allmcps" / "docs" / "listing-research.md"
PLAN = REPO_ROOT / "socialblade-creator-stats" / "allmcps" / "docs" / "launch-plan.md"
SUBMISSION = REPO_ROOT / "socialblade-creator-stats" / "allmcps" / "SUBMISSION.md"
EVIDENCE = REPO_ROOT / "socialblade-creator-stats" / "allmcps" / "evidence" / "premise-2026-12-21.txt"
FORBIDDEN_DASHES = ("\u2014", "\u2013")
AI_TELL = re.compile(r"\b(?:delve|tapestry|seamless|unleash|unlock|empower|game[- ]chang\w*|revolutioniz\w*)\b", re.I)


class AllMcpsListingKitTests(unittest.TestCase):
    def setUp(self) -> None:
        self.kit = json.loads(KIT_JSON.read_text(encoding="utf-8"))

    def test_staged_kit_matches_submit_mcp_server_schema(self) -> None:
        self.assertEqual(self.kit["store"], "allmcps")
        self.assertEqual(self.kit["storeKey"], "allmcps-socialblade-creator-stats")
        self.assertEqual(self.kit["status"], "staged")
        self.assertIsNone(self.kit["publicUrl"])
        self.assertEqual(self.kit["submitTool"], "submit_mcp_server")
        self.assertEqual(self.kit["name"], "SocialBlade Creator Stats")
        # Required by the schema; deliberately null until Ben confirms the inbox
        # that receives the approval and claim email. Never guess it.
        self.assertIsNone(self.kit["email"])
        self.assertIn("claim", self.kit["emailNote"].lower())
        self.assertGreaterEqual(len(self.kit["tools"]), 18)
        self.assertIn("get_creator_stats", self.kit["tools"])

    def test_description_in_allmcps_card_range_and_category_is_exact_enum(self) -> None:
        desc = self.kit["description"]
        self.assertGreaterEqual(len(desc), 40)
        self.assertLessEqual(len(desc), 220, f"description is {len(desc)} chars")
        self.assertEqual(self.kit["category"], "\U0001f310 Social Media")
        for term in ("SocialBlade", "YouTube", "TikTok", "Instagram", "Twitch"):
            self.assertIn(term, desc)

    def test_tags_urls_endpoint_and_pricing(self) -> None:
        tags = self.kit["tags"]
        self.assertLessEqual(len(tags), 5)
        self.assertTrue(all(t == t.lower() and t.strip() for t in tags))
        self.assertEqual(len(tags), len(set(tags)))
        for required in ("socialblade", "youtube", "tiktok"):
            self.assertIn(required, tags)
        self.assertEqual(self.kit["url"], "https://github.com/benthepythondev00/socialblade-creator-stats")
        self.assertEqual(
            self.kit["websiteUrl"],
            "https://mcpize.com/mcp/socialblade-creator-stats?utm_source=allmcps&utm_medium=directory",
        )
        self.assertEqual(self.kit["remoteEndpoint"], "https://socialblade-creator-stats.mcpize.run/mcp")
        self.assertEqual(self.kit["pricingModel"], "freemium")
        self.assertEqual(self.kit["license"], "MIT")

    def test_icon_is_512_png(self) -> None:
        raw = ICON.read_bytes()
        self.assertEqual(raw[:8], b"\x89PNG\r\n\x1a\n")
        self.assertEqual(struct.unpack(">II", raw[16:24]), (512, 512))
        self.assertEqual(self.kit["logoPath"], "socialblade-creator-stats/icon.png")

    def test_copy_has_pricing_coverage_limits_and_no_ai_tells(self) -> None:
        blob = json.dumps(self.kit, ensure_ascii=False)
        for dash in FORBIDDEN_DASHES:
            self.assertNotIn(dash, blob)
        self.assertIsNone(AI_TELL.search(blob))
        low = blob.lower()
        for fact in ("free 50 calls/month", "pro $9", "business $29", "$0.01 usdc on base", "x402",
                     "18 read-only tools", "not_tracked", "bad_link"):
            self.assertIn(fact, low)
        self.assertIn("tools/list", self.kit["instructions"])
        self.assertIn("get_creator_stats", self.kit["instructions"])
        self.assertIn("https://socialblade-creator-stats.mcpize.run/mcp", self.kit["instructions"])

    def test_listing_research_records_allmcps_rivals_and_baseline(self) -> None:
        research = RESEARCH.read_text(encoding="utf-8")
        for heading in ("## Search terms", "## Rivals", "## Applied", "## Feature baseline",
                        "## AI search (GEO/AEO)", "## Rank after live"):
            self.assertIn(heading, research)
        self.assertIn("Store: AllMCPs", research)
        self.assertIn("not found of 30", research)
        rivals = re.findall(r"^- \[[^\]]+\]\((https://allmcps\.com/mcp/[a-z0-9-]+)\)", research, re.M)
        self.assertGreaterEqual(len(set(rivals)), 3, "expected 3+ AllMCPs rival listing URLs")
        baseline = re.findall(r"^- (.+): baseline .*; ours: yes, tested by .+$", research, re.M)
        self.assertGreaterEqual(len(baseline), 3)
        self.assertIn("differentiator", research)

    def test_launch_plan_submission_and_evidence_keep_states_separate(self) -> None:
        plan = PLAN.read_text(encoding="utf-8")
        for heading in ("## Day 1", "## Day 2-3", "## Day 4-7", "## Measure"):
            self.assertIn(heading, plan)
        submission = SUBMISSION.read_text(encoding="utf-8")
        for word in ("staged", "pending_review", "verified_public", "submit_mcp_server", "one submission only"):
            self.assertIn(word, submission.lower())
        evidence = EVIDENCE.read_text(encoding="utf-8")
        self.assertIn("30 servers for", evidence)
        self.assertIn("not listed", evidence.lower())
        for dash in FORBIDDEN_DASHES:
            for path in (RESEARCH, PLAN, SUBMISSION, EVIDENCE):
                self.assertNotIn(dash, path.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
