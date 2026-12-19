import json
import re
import subprocess
import sys
import unittest
from pathlib import Path

from scripts import socialblade_i18n as i18n

REPO_ROOT = Path(__file__).resolve().parent.parent
I18N_DIR = REPO_ROOT / "socialblade-creator-stats" / "i18n"
SERVER_JSON = REPO_ROOT / "socialblade-creator-stats" / "server.json"
PRODUCT_README = REPO_ROOT / "socialblade-creator-stats" / "README.md"
ROOT_LLMS = REPO_ROOT / "llms.txt"
AI_TELL = re.compile(r"\b(?:delve|tapestry|seamless|unleash|unlock|empower|game[- ]chang\w*|revolutioniz\w*)\b", re.I)
FORBIDDEN_LISTING_HOSTS = ("stripe.com", "gumroad.com", "paypal.com", "rapidapi.com", "apify.com", "api.market", "zyla.com")


def load_locale(locale: str) -> dict:
    return json.loads((I18N_DIR / f"{locale}.json").read_text(encoding="utf-8"))


class SocialBladeI18nPackTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.manifest = json.loads((I18N_DIR / "manifest.json").read_text(encoding="utf-8"))
        cls.locales = {loc: load_locale(loc) for loc in i18n.LOCALES}

    def test_validation_gate_passes(self) -> None:
        self.assertEqual(i18n.validate_pack(), [])

    def test_cli_check_passes(self) -> None:
        proc = subprocess.run(
            [sys.executable, str(REPO_ROOT / "scripts" / "socialblade_i18n.py"), "--check"],
            cwd=REPO_ROOT,
            capture_output=True,
            text=True,
            timeout=60,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)

    def test_facts_match_repo_canonical_metadata(self) -> None:
        server = json.loads(SERVER_JSON.read_text(encoding="utf-8"))
        meta = server["_meta"]["io.modelcontextprotocol.registry/publisher-provided"]
        facts = self.manifest["facts"]
        self.assertEqual(facts["tool_count"], 18)
        self.assertEqual(len(meta["tools"]), 18)
        self.assertEqual(set(facts["tools"]), {tool["name"] for tool in meta["tools"]})
        pricing = meta["pricing"]
        self.assertIn("50 calls/month", pricing["free"])
        self.assertIn("$9/month for 1,111 calls", pricing["pro"])
        self.assertIn("$29/month for 3,580 calls", pricing["business"])
        self.assertIn("$0.01 USDC on Base", pricing["x402"])
        self.assertEqual(facts["free_calls_per_month"], 50)
        self.assertEqual(facts["pro_calls_per_month"], 1111)
        self.assertEqual(facts["business_calls_per_month"], 3580)
        self.assertEqual(facts["pro_price_usd_month"], 9)
        self.assertEqual(facts["business_price_usd_month"], 29)
        self.assertEqual(facts["x402_price_usdc_per_call"], 0.01)

    def test_every_locale_has_full_unique_store_listing(self) -> None:
        payloads = {}
        for locale, data in self.locales.items():
            raw = (I18N_DIR / f"mcpize-listing.{locale}.json").read_text(encoding="utf-8")
            payload = json.loads(raw)
            payloads[locale] = payload
            self.assertEqual(payload["_meta"]["locale"], locale)
            self.assertEqual(payload["_meta"]["attribution_url"], self.manifest["canonical"]["listing_url"])
            self.assertEqual(set(payload) - {"_meta"}, {"name", "seo_title", "seo_description", "description", "long_description", "tags"})
            self.assertNotIn("\u2014", payload["long_description"])
            self.assertNotIn("\u2013", payload["long_description"])
            self.assertIsNone(AI_TELL.search(json.dumps(data, ensure_ascii=False)))
            for host in FORBIDDEN_LISTING_HOSTS:
                self.assertNotIn(host, raw, f"{locale} listing links forbidden external host {host}")
        self.assertEqual(len({p["description"] for p in payloads.values()}), len(i18n.LOCALES))
        self.assertEqual(len({p["long_description"] for p in payloads.values()}), len(i18n.LOCALES))
        self.assertEqual(len({p["seo_description"] for p in payloads.values()}), len(i18n.LOCALES))

    def test_every_locale_lists_all_tools_and_prices(self) -> None:
        tools = self.manifest["facts"]["tools"]
        for locale, data in self.locales.items():
            long_desc = data["store_listing"]["long_description"]
            for tool in tools:
                self.assertIn(tool, long_desc, f"{locale} missing {tool}")
            digits = re.sub(r"(?<=\d)[.,\s\u00a0\u202f](?=\d)", "", long_desc)
            for token in ("18", "$0.01", "USDC", "Base", "$9", "$29", "50"):
                self.assertIn(token, long_desc, f"{locale} long_description missing {token}")
            for quota in ("1111", "3580"):
                self.assertIn(quota, digits, f"{locale} long_description missing quota {quota}")

    def test_locale_script_and_language_signals(self) -> None:
        signals = {
            "de": ("Creator", r"[äöüß]", 20),
            "es": ("creadores", r"[áéíóúñ¿]", 20),
            "fr": ("créateurs", r"[éèêàçù]", 20),
            "pt-BR": ("criadores", r"[ãçéíóú]", 20),
            "ja": ("クリエイター", r"[\u3040-\u30ff\u4e00-\u9fff]", 30),
            "ko": ("크리에이터", r"[\uac00-\ud7af]", 20),
        }
        for locale, (word, script, minimum) in signals.items():
            data = self.locales[locale]
            text = data["store_listing"]["long_description"] + " " + data["store_listing"]["description"]
            self.assertIn(word, text, f"{locale} missing localized keyword {word!r}")
            self.assertGreaterEqual(len(re.findall(script, text)), minimum, f"{locale} lacks locale script text")

    def test_rendered_landing_pages_are_complete_and_navigable(self) -> None:
        endpoint = self.manifest["canonical"]["endpoint_url"]
        listing = self.manifest["canonical"]["listing_url"]
        for locale in i18n.LOCALES:
            page = (I18N_DIR / f"README.{locale}.md").read_text(encoding="utf-8")
            self.assertTrue(page.startswith("# "), locale)
            self.assertIn(endpoint, page)
            self.assertIn(listing, page)
            self.assertIn("Authorization: Bearer YOUR_MCPIZE_KEY", page)
            self.assertIn("curl -s", page)
            self.assertIn(self.locales[locale]["language_name"], page)
            for other in i18n.LOCALES:
                if other != locale:
                    self.assertIn(f"README.{other}.md", page)
            self.assertNotIn("\u2014", page)
            self.assertNotIn("\u2013", page)
            self.assertIsNone(AI_TELL.search(page))

    def test_rendered_llm_summaries_answer_buyer_questions(self) -> None:
        for locale in i18n.LOCALES:
            text = (I18N_DIR / f"llms.{locale}.txt").read_text(encoding="utf-8")
            self.assertIn(self.manifest["canonical"]["endpoint_url"], text)
            self.assertIn(self.manifest["canonical"]["listing_url"], text)
            self.assertIn("$0.01 USDC", text)
            self.assertIn("50", text)
            digits = re.sub(r"(?<=\d)[.,\s\u00a0\u202f](?=\d)", "", text)
            self.assertIn("1111", digits)
            self.assertIn("3580", digits)
            self.assertGreaterEqual(len(re.findall(r"^### ", text, re.M)), 5)
            self.assertIsNone(AI_TELL.search(text))

    def test_structured_data_matches_landing_faq_and_offers(self) -> None:
        expected_prices = {"0", "9", "29", "0.01"}
        for locale, data in self.locales.items():
            doc = json.loads((I18N_DIR / f"schema.{locale}.jsonld").read_text(encoding="utf-8"))
            self.assertEqual(doc["@context"], "https://schema.org")
            app, faq = doc["@graph"]
            self.assertEqual(app["@type"], "SoftwareApplication")
            self.assertEqual(app["inLanguage"], locale)
            self.assertEqual(app["description"], data["store_listing"]["description"])
            self.assertEqual({offer["price"] for offer in app["offers"]}, expected_prices)
            self.assertEqual(faq["@type"], "FAQPage")
            questions = [q["name"] for q in faq["mainEntity"]]
            self.assertEqual(questions, [q["question"] for q in data["landing"]["faq"]])
            self.assertTrue(all(len(q["acceptedAnswer"]["text"]) > 40 for q in faq["mainEntity"]))

    def test_hreflang_alternates_are_https_and_complete(self) -> None:
        href = json.loads((I18N_DIR / "hreflang.json").read_text(encoding="utf-8"))
        codes = [row["hreflang"] for row in href["alternates"]]
        self.assertEqual(codes, [*i18n.LOCALES, "x-default"])
        self.assertEqual(len({row["href"] for row in href["alternates"]}), len(codes))
        for row in href["alternates"]:
            self.assertTrue(row["href"].startswith("https://github.com/benthepythondev00/apify-web-data-mcp/"))

    def test_public_docs_link_every_localized_page(self) -> None:
        readme = PRODUCT_README.read_text(encoding="utf-8")
        root_llms = ROOT_LLMS.read_text(encoding="utf-8")
        for locale in i18n.LOCALES:
            self.assertIn(f"i18n/README.{locale}.md", readme)
            self.assertIn(f"i18n/mcpize-listing.{locale}.json", readme)
            self.assertIn(f"i18n/llms.{locale}.txt", root_llms)
        self.assertIn("scripts/socialblade_i18n.py --check", readme)

    def test_rendered_outputs_are_deterministic(self) -> None:
        outputs = i18n.render_outputs(self.manifest, self.locales)
        for path, content in outputs.items():
            self.assertEqual(path.read_text(encoding="utf-8"), content, path.name)


if __name__ == "__main__":
    unittest.main()
