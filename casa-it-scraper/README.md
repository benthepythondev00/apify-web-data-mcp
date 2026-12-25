# Casa.it Scraper MCP Wrapper Kit for Apify (MIT)

Casa.it Scraper MCP is an open-source, MIT-licensed Model Context Protocol (MCP) stdio wrapper and hosted MCP configuration kit for the [Casa.it Scraper - Italy Real Estate](https://apify.com/benthepythondev/casa-it-scraper) Actor on Apify. It connects Claude Desktop, Claude Code, Cursor, VS Code, Windsurf, Codex CLI, and OpenAI Agents SDK to live Italian residential property listings on Casa.it (47 structured fields per row, sale and rent channels, EUR price, surface in square meters, rooms, floor, GPS coordinates, and real estate agency phone numbers) without a headless browser, Italian residential proxy pool, or Casa.it login.

- **Runtimes:** Zero-dependency Node.js (`>= 18`, `src/server.mjs`) and Python (`>= 3.10`, `python/casa_it_apify_mcp.py`)
- **Apify Actor:** [benthepythondev/casa-it-scraper](https://apify.com/benthepythondev/casa-it-scraper) (Actor ID `j1Ll7mlyBbCKIqyCR`, 1,071 total runs, 76 total users, 309/309 succeeded in the last 30 days, build `1.0.34`)
- **Hosted Apify MCP:** `https://mcp.apify.com/?actors=benthepythondev/casa-it-scraper` (tool `benthepythondev--casa-it-scraper`)
- **REST Endpoint:** `POST https://api.apify.com/v2/acts/benthepythondev~casa-it-scraper/run-sync-get-dataset-items?clean=true&format=json`
- **Companion templates:** [n8n and Make.com workflow templates](https://github.com/benthepythondev00/apify-casa-it-scraper-n8n-make-templates)
- **License:** MIT (`LICENSE`)
- **Author:** [benthepythondev00](https://github.com/benthepythondev00)
- **Last verified:** 2026-12-25 (live Apify run `QM1fbk9APsqjuzJ3b`, dataset `STqml6YtnfZ7gXWS1`, 3 Milano sale listings, 47 fields per row)

## Why use this instead of building a custom Casa.it scraper?

| Requirement | DIY Casa.it Scraper | Casa.it Scraper on Apify |
|---|---|---|
| Browser and Italian proxies | Headless browser, Italian residential IPs, anti-bot maintenance | Handled inside the Apify Actor runtime; authenticate only with `APIFY_TOKEN` |
| Structured Italian property fields | Custom parsing of `window.__INITIAL_STATE__` and `__NEXT_DATA__` | 47 flat fields including `price`, `area_sqm`, `rooms`, `bathrooms`, `floor`, `energy_class`, `is_auction`, `latitude`, `longitude`, `agency`, `agency_phone`, `agency_address` |
| Detail-page enrichment | Separate listing crawler for condo fees and price per sqm | Built-in `includeDetails: true` or direct `startUrls` returning `price_per_sqm`, `condo_fees`, `published_or_updated_date`, and up to 40 photos |
| Sale and rent coverage | Maintain separate parsers for vendita and affitto pages | Single `channel` switch (`sale` or `rent`) plus support for any filtered Casa.it `searchUrls` |
| Cost control | Uncapped proxy bandwidth and browser compute bills | Pay-per-event pricing with optional `maxTotalChargeUsd` spend cap per call |

This project is an independent open-source wrapper and is not affiliated with Casa.it or Idealista/Casa.it Group.

## What tools does this MCP server provide?

All four tools are read-only (`readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: true`).

| Tool | Purpose | Key arguments |
|---|---|---|
| `search_casa_it_listings` | Search Italian Casa.it listings for sale or rent with all 47 raw fields | `locations`, `channel`, `searchUrls`, `includeDetails`, `maxResults`, `maxTotalChargeUsd` |
| `get_casa_it_listing_details` | Enrich up to 20 direct Casa.it `/immobili/<id>/` URLs with `includeDetails: true` | `listingUrls`, `maxTotalChargeUsd` |
| `find_casa_it_agency_leads` | Filter and rank Italian real estate agency leads by phone presence, auction status, price, rooms, and surface | `locations`, `channel`, `requirePhone`, `excludeAuctions`, `minPrice`, `maxPrice`, `minRooms`, `minAreaSqm` |
| `summarize_casa_it_market` | Aggregate listing counts, auction share, phone share, min/median/max EUR price, median EUR/sqm, zone breakdown, and top 5 agencies | `locations`, `channel`, `searchUrls`, `maxResults` |

## Quick start (2 minutes)

1. Get your Apify API token from [Apify Console Integrations](https://console.apify.com/settings/integrations) and review the Actor on [Apify Store](https://apify.com/benthepythondev/casa-it-scraper).
2. Clone this repository (no `npm install` or `pip install` needed):

```bash
git clone https://github.com/benthepythondev00/apify-casa-it-scraper-mcp.git
cd apify-casa-it-scraper-mcp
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
    "apify-casa-it": {
      "url": "https://mcp.apify.com/?actors=benthepythondev/casa-it-scraper",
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
    "apify-casa-it-scraper": {
      "command": "node",
      "args": ["/ABSOLUTE/PATH/TO/apify-casa-it-scraper-mcp/src/server.mjs"],
      "env": {
        "APIFY_TOKEN": "YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

### Claude Code (`configs/claude-code.md`)

```bash
claude mcp add apify-casa-it-scraper \
  -e APIFY_TOKEN=YOUR_APIFY_TOKEN \
  -- node "/ABSOLUTE/PATH/TO/apify-casa-it-scraper-mcp/src/server.mjs"
```

### Cursor (`configs/cursor.mcp.json`) and Windsurf (`configs/windsurf.mcp.json`)

```json
{
  "mcpServers": {
    "apify-casa-it-scraper": {
      "command": "node",
      "args": ["/ABSOLUTE/PATH/TO/apify-casa-it-scraper-mcp/src/server.mjs"],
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
[mcp_servers.apify-casa-it-scraper]
command = "node"
args = ["/ABSOLUTE/PATH/TO/apify-casa-it-scraper-mcp/src/server.mjs"]

[mcp_servers.apify-casa-it-scraper.env]
APIFY_TOKEN = "YOUR_APIFY_TOKEN"
```

### Python runtime alternative

Replace `"command": "node"` and `"src/server.mjs"` with `"command": "python3"` and `"python/casa_it_apify_mcp.py"` in any config above. Both runtimes expose the exact same four MCP tools and JSON-RPC 2.0 interface.

### OpenAI Responses API and Agents SDK

- Remote MCP config: `configs/chatgpt-responses-api.json`
- Python Agents SDK stdio script: `configs/openai-agents-sdk.py`
- Ready-to-run prompts: `prompts.md`

## Live sample output (verified 2026-12-25)

The full 3-listing JSON dataset from Apify run `QM1fbk9APsqjuzJ3b` (dataset `STqml6YtnfZ7gXWS1`, build `1.0.34`) is committed in `examples/live-sample-listings.json`. Request payload:

```json
{
  "locations": ["milano"],
  "channel": "sale",
  "includeDetails": false,
  "maxResults": 3
}
```

Excerpt from listing `55508816`:

```json
{
  "id": 55508816,
  "url": "https://www.casa.it/immobili/55508816/",
  "channel": "sale",
  "title": "Trilocale in Via Natale Battaglia 29",
  "property_type": "appartamento",
  "price": 435000,
  "currency": "EUR",
  "area_sqm": 85,
  "rooms": 3,
  "bathrooms": 1,
  "floor": "1° piano",
  "availability": "libero",
  "is_auction": false,
  "district": "Casoretto-NoLo",
  "zone": "NoLo-Parco Trotter",
  "city": "Milano",
  "region": "Lombardia",
  "latitude": 45.489805,
  "longitude": 9.213626,
  "agency": "Studio Domino di Antonio Vagnino",
  "agency_phone": "0299944765",
  "agency_address": "Milano, Viale Gran Sasso 11",
  "agency_url": "https://www.casa.it/agenzie/studio-domino-di-antonio-vagnino-1112876/",
  "agency_website": "https://www.studiodominomilano.com/"
}
```

## Apify pay-per-event pricing

Verified from [Casa.it Scraper - Italy Real Estate on Apify](https://apify.com/benthepythondev/casa-it-scraper) on 2026-12-25:

| Apify Plan | Per Saved Listing (`apify-default-dataset-item`) | Per 1,000 Listings | Run Start (`apify-actor-start`, per GB) |
|---|---|---|---|
| Free | $0.005 | $5.00 | $0.00005 |
| Bronze | $0.0045 | $4.50 | $0.000045 |
| Silver | $0.00425 | $4.25 | $0.0000425 |
| Gold | $0.004 | $4.00 | $0.00004 |
| Platinum | $0.004 | $4.00 | $0.00004 |
| Diamond | $0.004 | $4.00 | $0.00004 |

## Frequently asked questions

### What data does the Casa.it Scraper MCP server return?
Each listing includes 47 flat fields covering EUR asking price, surface in square meters, rooms, bathrooms, floor, energy class, auction flag, street, district, zone, city, province, region, GPS coordinates, agency name, agency phone number, office address, agency website, and listing URL.

### Can I pass filtered Casa.it search URLs or single listing URLs?
Yes. Pass any filtered Casa.it search URL in `searchUrls` on `search_casa_it_listings`, or pass up to 20 direct `/immobili/<id>/` URLs to `get_casa_it_listing_details` for full detail-page enrichment.

### Do I need Italian residential proxies or a Casa.it account?
No. Anti-bot handling and Italian residential routing run inside the Apify Actor. You only provide your `APIFY_TOKEN`.

### Are there n8n or Make.com templates for Casa.it?
Yes. See the companion MIT-licensed template repository: [benthepythondev00/apify-casa-it-scraper-n8n-make-templates](https://github.com/benthepythondev00/apify-casa-it-scraper-n8n-make-templates).
