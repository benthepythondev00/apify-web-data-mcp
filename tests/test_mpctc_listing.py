import json
import re
import struct
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
KIT_JSON = REPO_ROOT / "socialblade-creator-stats" / "mpctc" / "kit.json"
ICON = REPO_ROOT / "socialblade-creator-stats" / "icon.png"
RESEARCH = REPO_ROOT / "socialblade-creator-stats" / "mpctc" / "docs" / "listing-research.md"
PLAN = REPO_ROOT / "socialblade-creator-stats" / "mpctc" / "docs" / "launch-plan.md"
SUBMISSION = REPO_ROOT / "socialblade-creator-stats" / "mpctc" / "docs" / "submission.md"
FORBIDDEN_DASHES = ("\u2014", "\u2013")
AI_TELL = re.compile(r"\b(?:delve|tapestry|seamless|unleash|unlock|empower|game[- ]chang\w*|revolutioniz\w*)\b", re.I)


class MpcTcListingKitTests(unittest.TestCase):
    def setUp(self) -> None:
        self.kit = json.loads(KIT_JSON.read_text(encoding="utf-8"))

    def test_form_fields_match_live_submit_form(self) -> None:
        self.assertEqual(self.kit["store"], "mcp.tc")
        self.assertEqual(self.kit["storeKey"], "mcp-tc-socialblade-creator-stats")
        self.assertEqual(self.kit["status"], "staged")
        self.assertIsNone(self.kit["publicUrl"])
        self.assertEqual(self.kit["submitUrl"], "https://mcp.tc/submit")
        self.assertEqual(self.kit["serverUrl"], "https://socialblade-creator-stats.mcpize.run/mcp")
        self.assertLessEqual(len(self.kit["note"]), 500)
        self.assertGreater(len(self.kit["note"]), 100)
        self.assertFalse(self.kit["formFields"]["accountNeeded"])
        self.assertTrue(self.kit["formFields"]["oneListingPerServer"])

    def test_tools_match_live_server_card(self) -> None:
        self.assertEqual(len(self.kit["tools"]), 18)
        self.assertEqual(self.kit["tools"][0], "get_creator_stats")
        self.assertEqual(self.kit["tools"][1], "get_top_creators")
        self.assertEqual(len(set(self.kit["tools"])), 18)

    def test_copy_states_access_model_and_pricing(self) -> None:
        blob = json.dumps(self.kit, ensure_ascii=False)
        for dash in FORBIDDEN_DASHES:
            self.assertNotIn(dash, blob)
        self.assertIsNone(AI_TELL.search(blob))
        low = blob.lower()
        for fact in ("free 50 calls/month", "pro $9", "business $29", "$0.01 usdc on base", "x402",
                     "18 read-only tools", "no account needed", "not_tracked", "bad_link",
                     "streamable http"):
            self.assertIn(fact, low)
        self.assertIn("https://mcpize.com/mcp/socialblade-creator-stats?utm_source=mcp-tc&utm_medium=directory",
                      self.kit["websiteUrl"])

    def test_icon_is_512_png(self) -> None:
        raw = ICON.read_bytes()
        self.assertLessEqual(len(raw), 2 * 1024 * 1024)
        self.assertEqual(raw[:8], b"\x89PNG\r\n\x1a\n")
        width, height = struct.unpack(">II", raw[16:24])
        self.assertEqual((width, height), (512, 512))

    def test_listing_research_records_mtc_rivals_and_baseline(self) -> None:
        research = RESEARCH.read_text(encoding="utf-8")
        for heading in ("## Search terms", "## Rivals", "## Applied", "## Feature baseline",
                        "## AI search (GEO/AEO)", "## Rank after live"):
            self.assertIn(heading, research)
        self.assertIn("Store: mcp.tc", research)
        self.assertIn("not found of 2657", research)
        rivals = re.findall(r"^- \[[^\]]+\]\((https://mcp\.tc/i/[a-z0-9-]+)\)", research, re.M)
        self.assertGreaterEqual(len(set(rivals)), 3, "expected 3+ mcp.tc rival listing URLs")
        baseline = re.findall(r"^- (.+): baseline .*; ours: yes, tested by .+$", research, re.M)
        self.assertGreaterEqual(len(baseline), 3)
        self.assertIn("differentiator", research)

    def test_launch_plan_and_submission_doc_keep_states_separate(self) -> None:
        plan = PLAN.read_text(encoding="utf-8")
        for heading in ("## Day 1", "## Day 2-3", "## Day 4-7", "## Measure"):
            self.assertIn(heading, plan)
        submission = SUBMISSION.read_text(encoding="utf-8")
        for word in ("staged", "pending", "verified_public", "No account needed"):
            self.assertIn(word, submission)
        for dash in FORBIDDEN_DASHES:
            for path in (RESEARCH, PLAN, SUBMISSION):
                self.assertNotIn(dash, path.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
