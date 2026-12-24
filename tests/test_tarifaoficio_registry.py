import json
import unittest
from pathlib import Path

from scripts.validate_mcp_schemas import validate_server_json

REPO_ROOT = Path(__file__).resolve().parent.parent
ENTRY = REPO_ROOT / "tarifaoficio" / "server.json"


class TarifaOficioRegistryTests(unittest.TestCase):
    def setUp(self) -> None:
        self.data = json.loads(ENTRY.read_text(encoding="utf-8"))

    def test_entry_valid_with_keyless_contractor_description(self) -> None:
        self.assertEqual(validate_server_json(ENTRY), [])
        desc = self.data["description"]
        self.assertLessEqual(len(desc), 100)
        self.assertIn("keyless", desc.lower())
        self.assertIn("contractor", desc.lower())
        self.assertIn("50 states", desc)
        self.assertIn("10 trades", desc)

    def test_version_bumped_for_description_change(self) -> None:
        self.assertEqual(self.data["name"], "io.github.benthepythondev00/tarifaoficio")
        self.assertEqual(self.data["version"], "1.0.1")

    def test_website_remote_and_repository_preserved(self) -> None:
        self.assertEqual(self.data["websiteUrl"], "https://tarifa.listingrail.com/mcp")
        self.assertEqual(
            self.data["remotes"],
            [{"type": "streamable-http", "url": "https://tarifa.listingrail.com/mcp"}],
        )
        self.assertEqual(
            self.data["repository"]["url"],
            "https://github.com/benthepythondev00/apify-web-data-mcp",
        )
        self.assertEqual(self.data["repository"]["subfolder"], "tarifaoficio")

    def test_no_commercial_upsell_links_or_prices(self) -> None:
        blob = json.dumps(self.data).lower()
        for marker in ("$19", "pro plan", "cotizador-pdf", "stripe", "gumroad", "rapidapi", "mcpize", "apify.com"):
            self.assertNotIn(marker, blob)


if __name__ == "__main__":
    unittest.main()
