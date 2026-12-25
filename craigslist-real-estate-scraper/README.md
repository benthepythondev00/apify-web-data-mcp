# Craigslist Real Estate Scraper MCP Wrapper Kit for Apify (MIT)

Craigslist Real Estate Scraper MCP is an open-source, MIT-licensed Model Context Protocol (MCP) stdio wrapper and hosted MCP configuration kit for the [Craigslist Real Estate Scraper - FSBO Listings & Rentals](https://apify.com/benthepythondev/craigslist-real-estate-scraper) Actor on Apify. It connects Claude Desktop, Claude Code, Cursor, VS Code, Windsurf, Codex CLI, and OpenAI Agents SDK to live Craigslist FSBO homes, apartments, rooms, sublets, and vacation rentals (31 structured fields per row, stateful new-listing and price-drop monitor mode, neighborhood price-vs-median benchmarks, scam flags, poster phones and emails, and 0-100 lead scores) without a headless browser, proxy pool, or Craigslist account.

- **Runtimes:** Zero-dependency Node.js (`>= 18`, `src/server.mjs`) and Python (`>= 3.10`, `python/craigslist_apify_mcp.py`)
- **Apify Actor:** [benthepythondev/craigslist-real-estate-scraper](https://apify.com/benthepythondev/craigslist-real-estate-scraper) (Actor ID `Z5xc8Ctkm9ikROefR`, 2,563 total runs, 164 total users, 280/281 succeeded in the last 30 days, build `1.0.69`)
- **Hosted Apify MCP:** `https://mcp.apify.com/?actors=benthepythondev/craigslist-real-estate-scraper` (tool `benthepythondev--craigslist-real-estate-scraper`)
- **REST Endpoint:** `POST https://api.apify.com/v2/acts/benthepythondev~craigslist-real-estate-scraper/run-sync-get-dataset-items?clean=true&format=json`
- **Companion templates:** [n8n and Make.com workflow templates](https://github.com/benthepythondev00/apify-craigslist-real-estate-scraper-n8n-make-templates)
- **License:** MIT (`LICENSE`)
- **Author:** [benthepythondev00](https://github.com/benthepythondev00)
- **Last verified:** 2026-12-25 (live Apify run `jFS8sIsSTElYszYVc`, dataset `0VpxRzcGl9YGAbStM`, 5 SF Bay listings, 31 fields per row)

## Why use this instead of building a custom Craigslist scraper?

| Requirement | DIY Craigslist Scraper | Craigslist Real Estate Scraper on Apify |
|---|---|---|
| Proxies and anti-bot handling | Rotating residential proxies, HTML and JSON parser upkeep across subdomains | Managed inside the Apify Actor runtime; authenticate only with `APIFY_TOKEN` |
| Structured FSBO and rental fields | Fragile regex parsing for beds, baths, sqft, coordinates, and photos | 31 flat fields including `price`, `bedrooms`, `bathrooms`, `sqft`, `latitude`, `longitude`, `by_owner`, `phone_numbers`, `emails`, `lead_score` |
| Pricing benchmarks and scam filtering | Build your own comparable-price store and outlier rules | Built-in `medianGroup`, `medianGroupPrice`, `priceVsMedianPct`, and `possibleScam` flags |
| Stateful monitoring | Persist seen post IDs and price history externally | Opt-in `onlyNew: true` and `trackPriceDrops: true` via Apify Key-Value Store (`changeType`, `previousPrice`, `priceDropPct`) |
| Removed-posting verification | Custom HTTP status and body heuristics | Built-in `direct_urls` mode returning `isDeleted: true` and `removedReason` (`deleted`, `expired`, `flagged`, `not_found`) |
| Spend control | Uncapped proxy and compute bills | Pay-per-event pricing with optional `maxTotalChargeUsd` spend cap per call |

This project is an independent open-source wrapper and is not affiliated with Craigslist.

## What tools does this MCP server provide?

All four tools are read-only (`readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: true`).

| Tool | Purpose | Key arguments |
|---|---|---|
| `search_craigslist_listings` | Search Craigslist rentals, FSBO homes, rooms, sublets, or vacation rentals with all 31 raw fields and optional monitor mode | `city`, `category`, `listingType`, `minPrice`, `maxPrice`, `minBedrooms`, `searchQuery`, `postalCode`, `searchDistance`, `maxListings`, `onlyNew`, `trackPriceDrops`, `monitorId`, `maxTotalChargeUsd` |
| `find_fsbo_and_underpriced_deals` | Search Craigslist and filter/rank high-intent deals by `lead_score`, `byOwnerOnly`, scam exclusion, `maxPriceVsMedianPct`, and `requireContact` | `city`, `category`, `listingType`, `byOwnerOnly`, `minLeadScore`, `excludePossibleScams`, `maxPriceVsMedianPct`, `requireContact`, `maxListings` |
| `check_craigslist_listing_urls` | Inspect up to 500 direct Craigslist URLs in `direct_urls` mode and detect removed postings (`isDeleted`, `removedReason`) | `listingUrls`, `includePhotos`, `includeContactInfo`, `includeLeadScore`, `maxTotalChargeUsd` |
| `summarize_craigslist_market` | Aggregate listing counts, min/median/max price, FSBO share, possible-scam count, contact share, average `lead_score`, bedroom breakdown, and top 5 leads | `city`, `category`, `listingType`, `minPrice`, `maxPrice`, `minBedrooms`, `maxListings` |

## Quick start (2 minutes)

1. Get your Apify API token from [Apify Console Integrations](https://console.apify.com/settings/integrations) and review the Actor on [Apify Store](https://apify.com/benthepythondev/craigslist-real-estate-scraper).
2. Clone this repository (no `npm install` or `pip install` needed):

```bash
git clone https://github.com/benthepythondev00/apify-craigslist-real-estate-scraper-mcp.git
cd apify-craigslist-real-estate-scraper-mcp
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
    "apify-craigslist-real-estate": {
      "url": "https://mcp.apify.com/?actors=benthepythondev/craigslist-real-estate-scraper",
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
    "apify-craigslist-real-estate": {
      "command": "node",
      "args": ["/ABSOLUTE/PATH/TO/apify-craigslist-real-estate-scraper-mcp/src/server.mjs"],
      "env": {
        "APIFY_TOKEN": "YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

### Claude Code (`configs/claude-code.md`)

```bash
claude mcp add apify-craigslist-real-estate \
  -e APIFY_TOKEN=YOUR_APIFY_TOKEN \
  -- node "/ABSOLUTE/PATH/TO/apify-craigslist-real-estate-scraper-mcp/src/server.mjs"
```

### Cursor (`configs/cursor.mcp.json`) and Windsurf (`configs/windsurf.mcp.json`)

```json
{
  "mcpServers": {
    "apify-craigslist-real-estate": {
      "command": "node",
      "args": ["/ABSOLUTE/PATH/TO/apify-craigslist-real-estate-scraper-mcp/src/server.mjs"],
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
[mcp_servers.apify-craigslist-real-estate]
command = "node"
args = ["/ABSOLUTE/PATH/TO/apify-craigslist-real-estate-scraper-mcp/src/server.mjs"]

[mcp_servers.apify-craigslist-real-estate.env]
APIFY_TOKEN = "YOUR_APIFY_TOKEN"
```

### ChatGPT Responses API (`configs/chatgpt-responses-api.json`) and OpenAI Agents SDK (`configs/openai-agents-sdk.py`)

Both files are ready to copy in `configs/`. To run the Python runtime instead of Node.js in any stdio config, replace `"command": "node"` with `"command": "python3"` and point `args` at `python/craigslist_apify_mcp.py`.

## Live sample output (verified 2026-12-25)

The full 5-listing dataset from Apify run `jFS8sIsSTElYszYVc` (dataset `0VpxRzcGl9YGAbStM`, build `1.0.69`) is committed in `examples/live-sample-listings.json`. Excerpt for listing `8010301923`:

```json
{
  "url": "https://www.craigslist.org/view/d/newark-two-story-bedrooms-baths-home/3tkh56qeNZ16An9rMbdWii",
  "source": "craigslist",
  "post_id": "8010301923",
  "title": "two-story 4 bedrooms, 3 baths home++",
  "price": 3731,
  "bedrooms": 4,
  "bathrooms": 3,
  "sqft": 2427,
  "neighborhood": "sfbay",
  "by_owner": true,
  "isDeleted": false,
  "possibleScam": false,
  "contact_available": true,
  "phone_numbers": [],
  "emails": [],
  "lead_score": 90
}
```

## Apify pay-per-event pricing

Verified from [Craigslist Real Estate Scraper on Apify](https://apify.com/benthepythondev/craigslist-real-estate-scraper) on 2026-12-25:

| Apify Plan | Per Saved Listing (`apify-default-dataset-item`) | Per 1,000 Listings | Run Start (`apify-actor-start`, per GB) |
|---|---|---|---|
| Free | $0.01 | $10.00 | $0.00005 |
| Bronze | $0.009 | $9.00 | $0.000045 |
| Silver | $0.0085 | $8.50 | $0.0000425 |
| Gold | $0.007 | $7.00 | $0.000035 |
| Platinum | $0.007 | $7.00 | $0.000035 |
| Diamond | $0.007 | $7.00 | $0.000035 |

Pass `maxTotalChargeUsd` on any tool call to enforce an exact per-run USD ceiling on Apify.

## Frequently asked questions

### Does this MCP server require a Craigslist login or browser?
No. All requests run inside the Apify Actor cloud runtime using your `APIFY_TOKEN`. No browser automation or proxy setup runs on your machine.

### How does FSBO filtering work across Craigslist categories?
Craigslist enforces `listingType: "owner"` and `listingType: "dealer"` natively on `category: "rea"` (Real Estate for Sale). For rentals (`apa`), rooms (`roo`), sublets (`sub`), and vacation rentals (`vac`), the Actor returns all listings and sets `by_owner` using posting text signals, which `find_fsbo_and_underpriced_deals` can filter with `byOwnerOnly: true`.

### Can I monitor new listings and price drops without paying for duplicate rows?
Yes. Pass `onlyNew: true`, `trackPriceDrops: true`, and a stable `monitorId` (for example `"sfbay-fsbo-watch"`). Quiet runs with zero new listings or price drops emit 0 rows.

### Are there n8n and Make.com templates for scheduled workflows?
Yes. See the companion MIT repository: [benthepythondev00/apify-craigslist-real-estate-scraper-n8n-make-templates](https://github.com/benthepythondev00/apify-craigslist-real-estate-scraper-n8n-make-templates).
