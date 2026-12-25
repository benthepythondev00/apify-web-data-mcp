# Zillow Search Scraper MCP Wrapper Kit for Apify (MIT)

Zillow Search Scraper MCP is an open-source, MIT-licensed Model Context Protocol (MCP) stdio wrapper and hosted MCP configuration kit for the [Zillow Search Scraper - Homes For Sale & Sold by City or ZIP](https://apify.com/benthepythondev/zillow-scraper) Actor on Apify. It connects Claude Desktop, Claude Code, Cursor, VS Code, Windsurf, Codex CLI, and OpenAI Agents SDK to live US Zillow for-sale and recently sold listings by city, 5-digit ZIP code, or Zillow search URL with automatic map tiling (no 500-result limit) and optional full property details (listing agent phone, price history, tax history, schools, climate risk, and photos) without a headless browser, proxy pool, or Zillow login.

- **Runtimes:** Zero-dependency Node.js (`>= 18`, `src/server.mjs`) and Python (`>= 3.10`, `python/zillow_apify_mcp.py`)
- **Apify Actor:** [benthepythondev/zillow-scraper](https://apify.com/benthepythondev/zillow-scraper) (Actor ID `SSFnU95bEOUwyqliq`, 953 total runs, 29/29 succeeded in the last 30 days, build `1.0.23`)
- **Hosted Apify MCP:** `https://mcp.apify.com/?actors=benthepythondev/zillow-scraper` (tool `benthepythondev--zillow-scraper`)
- **REST Endpoint:** `POST https://api.apify.com/v2/acts/benthepythondev~zillow-scraper/run-sync-get-dataset-items?clean=true&format=json`
- **Companion templates:** [n8n and Make.com workflow templates](https://github.com/benthepythondev00/apify-zillow-scraper-n8n-make-templates)
- **License:** MIT (`LICENSE`)
- **Author:** [benthepythondev00](https://github.com/benthepythondev00)
- **Last verified:** 2026-12-25 (live Apify run `p5zYZPdMUfU5ZQbJS`, dataset `raP9zt24GkYXbM5NX`, 3 Austin, TX homes for sale, 27 search fields per row)

## Why use this instead of building a custom Zillow scraper?

| Requirement | DIY Zillow Scraper | Zillow Search Scraper on Apify |
|---|---|---|
| Browser and anti-bot routing | Headless browser, residential proxy rotation, PerimeterX / payload maintenance | Handled inside the Apify Actor runtime with no browser startup; authenticate only with `APIFY_TOKEN` |
| 500 and 820 result ceiling | Truncated map views requiring custom bounding-box recursion | Automatic map-bound quadrant splitting and deduplication up to `maxResults: 100000` |
| Structured listing fields | Custom JSON/HTML parsing for price, sqft, tax assessed value, and broker | 27 flat search fields (`zpid`, `price`, `address`, `bedrooms`, `bathrooms`, `livingArea`, `lotSize`, `daysOnZillow`, `taxAssessedValue`, `brokerName`, `latitude`, `longitude`) |
| Full property details | Separate property-page scraper for agent phone, price history, and schools | Built-in `includeDetails: true` or `properties` lookup adding ~40 detail fields (`agentName`, `agentPhone`, `mlsId`, `priceHistory`, `taxHistory`, `schools`, `climateRisk`) |
| Cost control | Uncapped proxy bandwidth and browser compute bills | Pay-per-event pricing (`$2.00` per 1,000 listings on Free; `$1.70` on Gold+) with optional `maxTotalChargeUsd` spend cap per call |

This project is an independent open-source wrapper and is not affiliated with Zillow.

## What tools does this MCP server provide?

All four tools are read-only (`readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: true`).

| Tool | Purpose | Key arguments |
|---|---|---|
| `search_zillow_homes` | Search US Zillow homes for sale (`forSale`) or recently sold (`sold`) by city, ZIP code, or Zillow search URL | `locations`, `listingType`, `maxResults`, `minPrice`, `maxPrice`, `minBeds`, `minBaths`, `homeTypes`, `daysOnZillow`, `includeDetails`, `maxTotalChargeUsd` |
| `lookup_zillow_properties` | Fetch full property records for up to 50 specific Zillow URLs, ZPIDs, or street addresses | `properties`, `maxTotalChargeUsd` |
| `find_zillow_deals` | Search Zillow listings and filter/rank deals by price per sqft, days on Zillow, or discount below `taxAssessedValue` or `zestimate` | `locations`, `listingType`, `maxPricePerSqft`, `minDaysOnZillow`, `maxDaysOnZillow`, `belowTaxAssessedOnly`, `belowZestimateOnly` |
| `summarize_zillow_market` | Aggregate listing count, min/median/max price, median price per sqft, median days on Zillow, 3D tour share, home-type counts, ZIP counts, and top 5 lowest price-per-sqft homes | `locations`, `listingType`, `minPrice`, `maxPrice`, `minBeds`, `minBaths`, `homeTypes`, `daysOnZillow`, `maxResults` |

## Quick start (2 minutes)

1. Get your Apify API token from [Apify Console Integrations](https://console.apify.com/settings/integrations) and review the Actor on [Apify Store](https://apify.com/benthepythondev/zillow-scraper).
2. Clone this repository (no `npm install` or `pip install` needed):

```bash
git clone https://github.com/benthepythondev00/apify-zillow-scraper-mcp.git
cd apify-zillow-scraper-mcp
```

3. Run the offline test suite to verify both runtimes:

```bash
node --test tests/test_wrapper.mjs
python3 -m unittest discover -s tests -p "test_*.py" -v
```

4. Add the server to your MCP client using the copy-paste configs below, or connect directly to Hosted Apify MCP without a local clone.

## Copy-paste MCP client configs

Ready-to-use config files live in `configs/`.

### Hosted Apify MCP (Streamable HTTP, no local clone)

```json
{
  "mcpServers": {
    "apify-zillow": {
      "url": "https://mcp.apify.com/?actors=benthepythondev/zillow-scraper",
      "headers": {
        "Authorization": "Bearer YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

### Claude Desktop (`configs/claude-desktop.json`)

```json
{
  "mcpServers": {
    "apify-zillow-scraper": {
      "command": "node",
      "args": ["/ABSOLUTE/PATH/TO/apify-zillow-scraper-mcp/src/server.mjs"],
      "env": {
        "APIFY_TOKEN": "YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

### Claude Code (`configs/claude-code.md`)

```bash
claude mcp add apify-zillow-scraper \
  -e APIFY_TOKEN=YOUR_APIFY_TOKEN \
  -- node "/ABSOLUTE/PATH/TO/apify-zillow-scraper-mcp/src/server.mjs"
```

### Cursor (`configs/cursor.mcp.json`) and Windsurf (`configs/windsurf.mcp.json`)

```json
{
  "mcpServers": {
    "apify-zillow-scraper": {
      "command": "node",
      "args": ["/ABSOLUTE/PATH/TO/apify-zillow-scraper-mcp/src/server.mjs"],
      "env": {
        "APIFY_TOKEN": "YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

### VS Code (`configs/vscode.mcp.json`)

Copy `configs/vscode.mcp.json` into `.vscode/mcp.json`. VS Code prompts for `APIFY_TOKEN` securely instead of storing it in plaintext.

### Codex CLI (`configs/codex-cli.toml`)

```toml
[mcp_servers.apify-zillow-scraper]
command = "node"
args = ["/ABSOLUTE/PATH/TO/apify-zillow-scraper-mcp/src/server.mjs"]

[mcp_servers.apify-zillow-scraper.env]
APIFY_TOKEN = "YOUR_APIFY_TOKEN"
```

### Python runtime alternative

Replace `"command": "node"` and `"src/server.mjs"` with `"command": "python3"` and `"python/zillow_apify_mcp.py"` in any config above. Both runtimes expose the exact same four MCP tools and JSON-RPC 2.0 interface.

### OpenAI Responses API and Agents SDK

- Remote MCP config: `configs/chatgpt-responses-api.json`
- Python Agents SDK stdio script: `configs/openai-agents-sdk.py`
- Ready-to-run prompts: `prompts.md`

## Live sample output (verified 2026-12-25)

The full 3-listing JSON dataset from Apify run `p5zYZPdMUfU5ZQbJS` (dataset `raP9zt24GkYXbM5NX`, build `1.0.23`) is committed in `examples/live-sample-listings.json`. Request payload:

```json
{
  "locations": ["Austin, TX"],
  "listingType": "forSale",
  "maxResults": 10,
  "daysOnZillow": "any",
  "includeDetails": false
}
```

Excerpt from ZPID `64737798`:

```json
{
  "zpid": "64737798",
  "listingType": "home",
  "url": "https://www.zillow.com/homedetails/11724-Dunfries-Ln-Austin-TX-78754/64737798_zpid/",
  "homeStatus": "FOR_SALE",
  "statusText": "Active",
  "price": 385000,
  "address": "11724 Dunfries Ln, Austin, TX 78754",
  "city": "Austin",
  "state": "TX",
  "zip": "78754",
  "bedrooms": 5,
  "bathrooms": 3,
  "livingArea": 3037,
  "lotSize": 7187,
  "homeType": "SINGLE_FAMILY",
  "daysOnZillow": 14,
  "taxAssessedValue": 405000,
  "brokerName": "LPT Realty LLC - Ascend Group",
  "has3DTour": true,
  "detailsLevel": "search"
}
```

## How much does it cost?

Verified from [Zillow Search Scraper on Apify](https://apify.com/benthepythondev/zillow-scraper) on 2026-12-25:

| Apify Plan | Per Listing (`apify-default-dataset-item`) | Per 1,000 Listings | Optional Property Details (`property-details`) | Run Start (`apify-actor-start`, per GB) |
|---|---|---|---|---|
| Free | $0.002 | $2.00 | +$0.003 ($5.00/1k total) | $0.00005 |
| Bronze | $0.0019 | $1.90 | +$0.00285 ($4.75/1k total) | $0.0000475 |
| Silver | $0.0018 | $1.80 | +$0.0027 ($4.50/1k total) | $0.000045 |
| Gold, Platinum, Diamond | $0.0017 | $1.70 | +$0.00255 ($4.25/1k total) | $0.0000425 |

Pass `maxTotalChargeUsd` to any MCP tool to cap spend per call.

## Frequently asked questions

### Does this MCP server bypass Zillow's 500-result limit?
Yes. The underlying [benthepythondev/zillow-scraper](https://apify.com/benthepythondev/zillow-scraper) Actor splits large areas into map tiles automatically and deduplicates results, so `maxResults` (up to 100,000) is the only cap.

### Can I pull recently sold comps as well as active listings?
Yes. Set `listingType: "sold"` and `daysOnZillow` (for example `"30"` or `"90"`) in `search_zillow_homes`, `find_zillow_deals`, or `summarize_zillow_market`.

### Do I need Node.js or Python packages to run this wrapper?
No. Both `src/server.mjs` (Node.js >= 18) and `python/zillow_apify_mcp.py` (Python >= 3.10) use only standard-library modules.

### Where can I find n8n and Make.com workflows for this Actor?
See the companion MIT-licensed template repository: [benthepythondev00/apify-zillow-scraper-n8n-make-templates](https://github.com/benthepythondev00/apify-zillow-scraper-n8n-make-templates).
