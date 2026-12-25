# Kleinanzeigen Immobilien Scraper MCP Server (MIT, Zero-Dependency Node.js + Python)

**Last updated:** 2026-12-25 | **Author:** [benthepythondev00](https://github.com/benthepythondev00) | **License:** MIT

Kleinanzeigen Immobilien Scraper MCP is an open-source Model Context Protocol (MCP) wrapper for **[Kleinanzeigen Immobilien Scraper - German Real Estate](https://apify.com/benthepythondev/kleinanzeigen-immobilien-scraper)** on Apify (`benthepythondev/kleinanzeigen-immobilien-scraper`, Actor ID `CLqZYBSXxsj0qpdw4`). It lets AI assistants including Claude Desktop, Claude Code, Cursor, VS Code, Windsurf, Codex CLI, and OpenAI Agents search German rental and for-sale property listings on `kleinanzeigen.de` without login or cookies, returning rooms (`Zimmer`), living space in m2 (`Wohnflaeche`), `Kaltmiete`, `Warmmiete`, `Nebenkosten`, deposit (`Kaution`), purchase price, property type, floor, availability, PLZ, city, seller name, `Von Privat` badge, gallery images, and listing URL.

## Quick start: how do I connect this MCP server?

You can connect either through the **Hosted Apify MCP** endpoint (Streamable HTTP, zero local install) or by running this **MIT stdio wrapper** locally with Node.js >= 18 or Python >= 3.10. Both paths use an Apify API token from [console.apify.com/settings/integrations](https://console.apify.com/settings/integrations).

### Option 1: Hosted Apify MCP (Streamable HTTP)

Point any MCP client that supports Streamable HTTP at:

```text
https://mcp.apify.com/?actors=benthepythondev/kleinanzeigen-immobilien-scraper
```

For Claude Code:

```bash
claude mcp add --transport http kleinanzeigen-immobilien-scraper \
  "https://mcp.apify.com/?actors=benthepythondev/kleinanzeigen-immobilien-scraper" \
  --header "Authorization: Bearer $APIFY_TOKEN"
```

### Option 2: Local MIT stdio wrapper (Node.js or Python, zero npm/pip packages)

```bash
git clone https://github.com/benthepythondev00/kleinanzeigen-immobilien-scraper-mcp.git
cd kleinanzeigen-immobilien-scraper-mcp
export APIFY_TOKEN="your_apify_token_here"

# Verify offline tests (Node.js + Python)
node --test tests/test_wrapper.mjs
python3 -m unittest discover -s tests -p "test_*.py" -v
```

Add to **Claude Desktop** (`claude_desktop_config.json`), **Cursor** (`.cursor/mcp.json`), or **Windsurf**:

```json
{
  "mcpServers": {
    "kleinanzeigen-immobilien-scraper": {
      "command": "node",
      "args": ["/ABSOLUTE/PATH/TO/kleinanzeigen-immobilien-scraper-mcp/src/server.mjs"],
      "env": {
        "APIFY_TOKEN": "YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

Ready-to-paste client configs are included in [`configs/`](./configs/):
- [`configs/claude-desktop.json`](./configs/claude-desktop.json)
- [`configs/claude-code.md`](./configs/claude-code.md)
- [`configs/cursor.mcp.json`](./configs/cursor.mcp.json)
- [`configs/vscode.mcp.json`](./configs/vscode.mcp.json)
- [`configs/windsurf.mcp.json`](./configs/windsurf.mcp.json)
- [`configs/codex-cli.toml`](./configs/codex-cli.toml)
- [`configs/chatgpt-responses-api.json`](./configs/chatgpt-responses-api.json)
- [`configs/openai-agents-sdk.py`](./configs/openai-agents-sdk.py)

## What MCP tools are included?

Every tool is annotated read-only (`readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: true`) and calls `POST https://api.apify.com/v2/acts/benthepythondev~kleinanzeigen-immobilien-scraper/run-sync-get-dataset-items` with German residential proxy defaults (`apifyProxyGroups: ["RESIDENTIAL"]`, `apifyProxyCountry: "DE"`).

| Tool | Purpose | Key Parameters |
|---|---|---|
| `search_kleinanzeigen_properties` | Search German rental or for-sale apartments and houses by offer type, PLZ/city, radius, keyword, rooms, m2, and max price | `offerType`, `locationCode`, `radiusKm`, `keyword`, `minRooms`, `minSqm`, `maxPrice`, `fetchDetails`, `maxResults`, `maxTotalChargeUsd` |
| `scrape_kleinanzeigen_property_urls` | Scrape 1 to 20 pasted browser-filtered `kleinanzeigen.de` real-estate search URLs | `startUrls`, `minRooms`, `minSqm`, `maxPrice`, `fetchDetails`, `maxResults`, `maxTotalChargeUsd` |
| `find_german_properties_with_filters` | Search and filter returned properties by private-landlord badge (`Von Privat`), max EUR/m2, max Warmmiete, property type, city/PLZ, or availability | `offerType`, `locationCode`, `privateOnly`, `maxRentPerSqmEur`, `maxWarmRentEur`, `propertyTypeContains`, `cityOrPlzContains`, `availableFromContains` |
| `summarize_german_property_market` | Aggregate listing count, private vs commercial landlord share, average Kaltmiete, average Warmmiete, average EUR/m2, average rooms/m2, property types, top locations, and top sellers | `offerType`, `locationCode`, `radiusKm`, `startUrls`, `maxResults` |

## What does live sample output look like?

The file [`examples/live-sample-properties.json`](./examples/live-sample-properties.json) contains unmodified rows returned by Apify run `1aaHofnsBtjQmrd1q` (executed `2026-12-23T05:20:36Z`, dataset `69qLsfGU7D8NGDpvB`):

```json
[
  {
    "ad_id": "3601994768",
    "title": "Befristetes Luxus Penthouse 3-12 Monate",
    "offer_type": "rent-apartment",
    "rooms": 8,
    "living_space_sqm": 308,
    "cold_rent_eur": 5500,
    "warm_rent_eur": 6500,
    "deposit_eur": 15000,
    "extra_costs_eur": 1000,
    "property_type": "Maisonette",
    "plz": "14199",
    "city": "Wilmersdorf",
    "seller_name": "Düttmann",
    "badges": ["14199 Wilmersdorf", "Von Privat", "308 m² · 8 Zi. · Online-Besichtigung"],
    "url": "https://www.kleinanzeigen.de/s-anzeige/befristetes-luxus-penthouse-3-12-monate/3601994768-203-3541"
  },
  {
    "ad_id": "3606121949",
    "title": "Erstbezug nach Sanierung: 3-Zi-Wohnung, 73 m², Zehlendorf",
    "offer_type": "rent-apartment",
    "rooms": 3,
    "living_space_sqm": 73,
    "cold_rent_eur": 1480,
    "warm_rent_eur": 1690,
    "deposit_eur": 4440,
    "extra_costs_eur": 90,
    "property_type": "Etagenwohnung",
    "plz": "14165",
    "city": "Zehlendorf",
    "seller_name": "Amir Koklan",
    "badges": ["14165 Zehlendorf", "Von Privat", "73 m² · 3 Zi."],
    "url": "https://www.kleinanzeigen.de/s-anzeige/erstbezug-nach-sanierung-3-zi-wohnung-73-m-zehlendorf/3606121949-203-3528"
  }
]
```

## How is Kleinanzeigen Immobilien Scraper priced on Apify?

Verified `2026-12-25` via the Apify API (`benthepythondev/kleinanzeigen-immobilien-scraper`, Pay per Event):

| Apify Plan Tier | Price per Property | Cost per 1,000 Properties | Actor Start |
|---|---|---|---|
| Free | `$0.01` | `$10.00` | `$0.00005` / GB |
| Bronze / Starter | `$0.009` | `$9.00` | `$0.000045` / GB |
| Silver / Scale | `$0.0085` | `$8.50` | `$0.0000425` / GB |
| Gold / Business | `$0.008` | `$8.00` | `$0.00004` / GB |
| Platinum | `$0.0075` | `$7.50` | `$0.0000375` / GB |
| Diamond | `$0.007` | `$7.00` | `$0.000035` / GB |

Pass `maxTotalChargeUsd` (for example `0.50`) to enforce a hard per-call spend cap.

## Frequently asked questions

### Does this MCP server require a Kleinanzeigen login or cookies?
No. The underlying Apify Actor scrapes public `kleinanzeigen.de` Immobilien pages through German residential proxies (`apifyProxyCountry: "DE"`) with no account or cookies required.

### Why use Kleinanzeigen for German real estate data alongside broker portals?
Kleinanzeigen is Germany's largest classifieds marketplace and carries a high share of direct-from-owner and private-landlord listings (`Von Privat`) that never appear on broker-only portals.

### Can I run this without Node.js?
Yes. Use `python/kleinanzeigen_immobilien_mcp.py` with Python >= 3.10 (zero third-party pip packages) or connect directly to the Hosted Apify MCP endpoint over Streamable HTTP.

## Companion resources

- **Apify Actor:** [https://apify.com/benthepythondev/kleinanzeigen-immobilien-scraper](https://apify.com/benthepythondev/kleinanzeigen-immobilien-scraper)
- **Hosted Apify MCP:** [https://mcp.apify.com/?actors=benthepythondev/kleinanzeigen-immobilien-scraper](https://mcp.apify.com/?actors=benthepythondev/kleinanzeigen-immobilien-scraper)
- **n8n and Make.com Workflow Templates (MIT):** [https://github.com/benthepythondev00/kleinanzeigen-immobilien-scraper-n8n-make-templates](https://github.com/benthepythondev00/kleinanzeigen-immobilien-scraper-n8n-make-templates)
- **Copy-paste agent prompts:** [`prompts.md`](./prompts.md)
