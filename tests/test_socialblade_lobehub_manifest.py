import json
import re
import struct
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
KIT_DIR = REPO_ROOT / "socialblade-creator-stats" / "lobehub"
MANIFEST = KIT_DIR / "lhm.plugin.json"
PACKAGE = KIT_DIR / "package.json"
README = KIT_DIR / "README.md"
SUBMISSION = KIT_DIR / "SUBMISSION.md"
RESEARCH = KIT_DIR / "docs" / "listing-research.md"
LAUNCH_PLAN = KIT_DIR / "docs" / "launch-plan.md"
FRAME = KIT_DIR / "frame-2026-12-21.json"
EVIDENCE = KIT_DIR / "evidence" / "live-probe-2026-12-21.txt"
SERVER_JSON = REPO_ROOT / "socialblade-creator-stats" / "server.json"
ICON = REPO_ROOT / "socialblade-creator-stats" / "icon.png"
AI_TELL = re.compile(r"\b(?:delve|tapestry|seamless|unleash|unlock|empower|game[- ]chang\w*|revolutioniz\w*)\b", re.I)
FORBIDDEN_HOSTS = ("stripe.com", "gumroad.com", "paypal.com", "rapidapi.com", "api.market", "zyla.com", "whop.com", "listingrail.com", "apify.com")


class SocialBladeLobeHubManifestTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        cls.package = json.loads(PACKAGE.read_text(encoding="utf-8"))
        cls.server = json.loads(SERVER_JSON.read_text(encoding="utf-8"))
        cls.evidence = EVIDENCE.read_text(encoding="utf-8")

    def test_manifest_fields_and_identity(self) -> None:
        self.assertRegex(self.manifest["identifier"], r"^[\da-z][\d_a-z-]*$")
        self.assertEqual(self.manifest["identifier"], "benthepythondev00-socialblade-creator-stats")
        self.assertEqual(self.manifest["name"], "SocialBlade Creator Stats: Influencer Vetting & Creator Analytics")
        self.assertEqual(self.manifest["version"], self.package["version"])
        self.assertEqual(self.manifest["cloudEndpoint"], "https://socialblade-creator-stats.mcpize.run/mcp")
        self.assertEqual(self.manifest["homepage"], "https://mcpize.com/mcp/socialblade-creator-stats")
        self.assertEqual(self.manifest["authorUrl"], "https://github.com/benthepythondev00")
        self.assertEqual(self.manifest["category"], "social")
        self.assertTrue(self.manifest["icon"].endswith("/socialblade-creator-stats/icon.png"))
        self.assertEqual(self.manifest["prompts"], [])
        self.assertEqual(self.manifest["resources"], [])
        self.assertEqual(self.package["name"], "socialblade-creator-stats")
        self.assertEqual(self.package["repository"], "https://github.com/benthepythondev00/socialblade-creator-stats")
        self.assertGreaterEqual(len(self.manifest["description"]), 120)
        self.assertLessEqual(len(self.manifest["description"]), 400)
        self.assertEqual(self.package["description"], self.manifest["description"])
        self.assertEqual(self.package["displayName"], self.manifest["name"])
        self.assertEqual(self.package["homepage"], self.manifest["homepage"])
        self.assertEqual(self.package["author"]["url"], self.manifest["authorUrl"])

    def test_manifest_tools_match_canonical_server(self) -> None:
        canonical = self.server["_meta"]["io.modelcontextprotocol.registry/publisher-provided"]["tools"]
        canonical_names = [tool["name"] for tool in canonical]
        manifest_tools = self.manifest["tools"]
        self.assertEqual(len(manifest_tools), 18)
        self.assertEqual([tool["name"] for tool in manifest_tools], canonical_names)
        for tool in manifest_tools:
            self.assertTrue(tool.get("name"))
            self.assertGreater(len(tool.get("description") or ""), 40, f"{tool['name']} description too thin")
            schema = tool.get("inputSchema")
            self.assertIsInstance(schema, dict)
            self.assertEqual(schema.get("type"), "object")
            self.assertIsInstance(schema.get("properties"), dict)
        by_name = {tool["name"]: tool for tool in manifest_tools}
        stats = by_name["get_creator_stats"]["inputSchema"]["properties"]
        for key in ("profiles", "platform", "include_history", "fields", "limit"):
            self.assertIn(key, stats)
        self.assertEqual(stats["profiles"]["maxItems"], 10)
        self.assertEqual(stats["limit"]["maximum"], 90)
        self.assertEqual(stats["limit"]["default"], 15)
        top = by_name["get_top_creators"]["inputSchema"]["properties"]
        self.assertEqual(top["limit"]["maximum"], 100)
        self.assertIn("grade", by_name["get_creator_stats"]["description"])
        self.assertIn("audience_spike_dates", by_name["get_creator_stats"]["description"])

    def test_live_facts_and_pricing(self) -> None:
        desc = self.manifest["description"]
        for required in ("18 read-only tools", "SocialBlade", "YouTube", "TikTok", "Instagram", "Twitch", "Free 50 calls/mo", "Pro $9/mo", "Business $29/mo", "$0.01 x402"):
            self.assertIn(required, desc)
        for stale in ("Free 100 calls", "Pro $9/1,000", "Business $29/5,000"):
            self.assertNotIn(stale, desc)
            self.assertNotIn(stale, README.read_text(encoding="utf-8"))
        self.assertIn("serverInfo={'name': 'SocialBlade Creator Stats', 'version': '2.14.7'", self.evidence)
        self.assertIn("tools/list: 18 tools", self.evidence)
        self.assertIn("HTTP/2 402", self.evidence)
        self.assertIn('"maxAmountRequired": "10000"', self.evidence)
        read_only_lines = re.findall(r"^  ([a-z0-9_]+): readOnlyHint=True ", self.evidence, re.M)
        self.assertEqual(len(read_only_lines), 18)
        self.assertEqual(set(read_only_lines), {tool["name"] for tool in self.manifest["tools"]})

    def test_icon_is_512_png_and_no_forbidden_hosts_or_tells(self) -> None:
        raw = ICON.read_bytes()[:24]
        self.assertEqual(raw[:8], b"\x89PNG\r\n\x1a\n")
        width, height = struct.unpack(">II", raw[16:24])
        self.assertEqual((width, height), (512, 512))
        for path in (MANIFEST, PACKAGE, README):
            text = path.read_text(encoding="utf-8")
            self.assertNotIn("\u2014", text, f"em dash in {path.name}")
            self.assertNotIn("\u2013", text, f"en dash in {path.name}")
            self.assertIsNone(AI_TELL.search(text), f"AI tell in {path.name}")
            lowered = text.lower()
            for host in FORBIDDEN_HOSTS:
                self.assertNotIn(host, lowered, f"{path.name} links forbidden host {host}")
        self.assertIn("MIT License", (KIT_DIR / "LICENSE").read_text(encoding="utf-8"))

    def test_listing_research_and_launch_plan(self) -> None:
        research = RESEARCH.read_text(encoding="utf-8")
        for heading in ("## Search terms", "## Rivals", "## Applied", "## Feature baseline", "## AI search (GEO/AEO)", "## Rank after live"):
            self.assertIn(heading, research)
        self.assertRegex(research, r"\b20\d\d-\d\d-\d\d\b")
        terms = re.findall(r"^-\s+[^:\n]+: rank before: .+$", research, re.M)
        self.assertGreaterEqual(len(terms), 3)
        rivals = re.findall(r"^-\s+\[[^\]]+\]\(https://lobehub\.com/mcp/[^)]+\):", research, re.M)
        self.assertGreaterEqual(len(rivals), 3)
        baseline = re.findall(r"^-\s+.+: baseline \([^)]+\).*ours: yes, tested by .+$", research, re.M)
        self.assertGreaterEqual(len(baseline), 3)
        geo = re.findall(r"^-\s+\"[^\"]+\": answered by .+$", research, re.M)
        self.assertGreaterEqual(len(geo), 2)
        plan = LAUNCH_PLAN.read_text(encoding="utf-8")
        for heading in ("## Day 1", "## Day 2-3", "## Day 4-7", "## Measure"):
            self.assertIn(heading, plan)
        self.assertIn("need_353eb369f2d54613", plan)

    def test_frame_contract_and_kit_notes(self) -> None:
        frame = json.loads(FRAME.read_text(encoding="utf-8"))
        keys = ["market", "competition", "voice", "synthesis", "economics", "distribution", "launch", "learn"]
        keys += [f"extra{i}" for i in range(1, 8)]
        for key in keys + ["weakSpots"]:
            self.assertIn(key, frame)
        for key in keys:
            entry = frame[key]
            self.assertIsInstance(entry, dict)
            self.assertTrue(len(str(entry.get("evidence") or "")) >= 30 or len(str(entry.get("skipped") or "")) >= 15, key)
        competitors = frame["competition"]["competitors"]
        self.assertGreaterEqual(len(competitors), 3)
        for comp in competitors:
            for field in ("name", "url", "price", "users", "rating", "complaints"):
                self.assertTrue(str(comp.get(field) or "").strip(), f"{comp.get('name')} missing {field}")
            self.assertTrue(comp["url"].startswith("https://"))
        self.assertGreaterEqual(len(frame["voice"]["quotes"]), 1)
        for quote in frame["voice"]["quotes"]:
            self.assertTrue(quote["text"])
            self.assertTrue(quote["url"].startswith("https://"))
        self.assertGreaterEqual(len(frame["beatLeader"]["rows"]), 3)
        for row in frame["beatLeader"]["rows"]:
            self.assertTrue(row["url"].startswith("https://"))
            self.assertTrue(row["complaints"])
            self.assertTrue(row["presentation"]["quote"])
        submission = SUBMISSION.read_text(encoding="utf-8")
        self.assertIn("HTTP 404", submission)
        self.assertIn("connected: false", submission)
        self.assertIn("No credentials found", submission)
        self.assertIn("need_353eb369f2d54613", submission)
        self.assertNotIn("gho_", submission)
        self.assertNotIn("session_token", submission)


if __name__ == "__main__":
    unittest.main()
