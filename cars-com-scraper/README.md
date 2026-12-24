# Cars.com Scraper MCP Wrapper Kit (MIT)

Cars.com Scraper MCP is an open-source, MIT-licensed Model Context Protocol (MCP) stdio wrapper and hosted MCP configuration kit for the [Cars.com Scraper - Vehicle Data & Deal Finder](https://apify.com/benthepythondev/cars-com-scraper) Actor on Apify. It connects Claude Desktop, Claude Code, Cursor, VS Code, Windsurf, Codex CLI, and OpenAI Agents SDK to live Cars.com used, new, and certified pre-owned vehicle listings with deal ratings, price history, a 0-100 flip score, VIN, CARFAX highlights, dealer contact details, and photos.

- **Runtimes:** Zero-dependency Node.js (`>= 18`, `src/server.mjs`) and Python (`>= 3.10`, `python/cars_com_mcp.py`)
- **Apify Actor:** [benthepythondev/cars-com-scraper](https://apify.com/benthepythondev/cars-com-scraper) (Actor ID `tcwgp4Dp3OyE1hzZ0`, 978/979 succeeded runs in the last 30 days, 102 users, 5.0 rating)
- **Hosted Apify MCP:** `https://mcp.apify.com/?actors=benthepythondev/cars-com-scraper`
- **REST Endpoint:** `POST https://api.apify.com/v2/acts/benthepythondev~cars-com-scraper/run-sync-get-dataset-items?clean=true&format=json`
- **Companion templates:** [n8n and Make.com workflow templates](https://github.com/benthepythondev00/cars-com-scraper-n8n-make-templates)
- **License:** MIT (`LICENSE`)
- **Author:** [benthepythondev00](https://github.com/benthepythondev00)
- **Last verified:** 2026-12-24 (live Apify run `ixpvdYzkVLotUB0r7`, dataset `OC7loDtIUvzRrjhBP`, 3 Toyota listings near ZIP `10001`)

## Why use this instead of building a custom Cars.com scraper?

| Requirement | DIY Cars.com Scraper | Cars.com Scraper on Apify |
|---|---|---|
| Anti-bot and proxies | Residential proxy rotation and GraphQL header maintenance | Handled in the Apify Actor runtime; authenticate only with `APIFY_TOKEN` |
| Arbitrage ranking | Manual market baseline math and ad-hoc heuristics | Built-in `deal_rating`, `price_vs_market`, `average_market_price`, and 0-100 `flip_score` |
| Price drop history | Requires storing daily snapshots yourself | Extracts full Cars.com `price_history`, `original_list_price`, `price_drop_amount`, and `days_on_market` |
| Incremental alerts | Re-scraping unchanged inventory on every schedule | Built-in `incrementalMode` returns only `NEW` and `UPDATED` rows with `changedFields` |
| Pricing predictability | Uncapped browser compute bills | Pay-per-event: $2.50 per 1,000 results on Free ($2.00 on Gold+) plus $0.00005 run start |

This project is an independent open-source wrapper and is not affiliated with Cars.com.

## What tools does this MCP server provide?

| Tool | Purpose | Key arguments |
|---|---|---|
| `search_cars_com_listings` | Search Cars.com vehicles by ZIP code, radius (10-500 miles), stock type, make, model, year, price, mileage, and deal rating | `zipCode`, `searchRadius`, `stockType`, `make`, `model`, `minPrice`, `maxPrice`, `maxMileage`, `dealRating`, `maxListings` |
| `scrape_cars_com_urls` | Read up to 20 direct Cars.com vehicle detail URLs (`/vehicledetail/...`) or browser-filtered search URLs (`/shopping/results/?...`) | `listingUrls`, `maxListings`, `incrementalMode`, `maxTotalChargeUsd` |
| `find_top_flip_deals` | Rank Cars.com vehicles by 0-100 `flip_score` descending with `minFlipScore` and `minPriceUnderMarket` filters | `zipCode`, `make`, `model`, `minFlipScore` (default 50), `minPriceUnderMarket`, `maxListings` |
| `summarize_vehicle_market` | Compute stock-type split, deal-rating counts, median/min/max price and mileage, average `flip_score`, average `days_on_market`, and largest price drop | `zipCode`, `make`, `model`, `stockType`, `maxListings` |

## Quick start (2 minutes)

1. Get your Apify API token from [Apify Console Integrations](https://console.apify.com/settings/integrations) and review the Actor on [Apify Store](https://apify.com/benthepythondev/cars-com-scraper).
2. Clone this repository (zero `npm install` or `pip install` needed):

```bash
git clone https://github.com/benthepythondev00/cars-com-scraper-mcp.git
cd cars-com-scraper-mcp
```

3. Run the offline test suite to verify both runtimes:

```bash
node --test tests/test_wrapper.mjs
python3 -m unittest discover -s tests -p "test_*.py" -v
```

4. Add the server to your MCP client using the copy-paste configs below (or connect directly to the hosted Apify MCP endpoint without cloning).

## Copy-paste MCP client configs

Ready-to-use config files live in `configs/`.

### Claude Desktop (`configs/claude-desktop.json`)

```json
{
  "mcpServers": {
    "cars-com-scraper": {
      "command": "node",
      "args": ["/ABSOLUTE/PATH/TO/cars-com-scraper-mcp/src/server.mjs"],
      "env": {
        "APIFY_TOKEN": "YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

### Claude Code (`configs/claude-code.md`)

Local stdio wrapper:

```bash
claude mcp add cars-com-scraper \
  -e APIFY_TOKEN=YOUR_APIFY_TOKEN \
  -- node "/ABSOLUTE/PATH/TO/cars-com-scraper-mcp/src/server.mjs"
```

Or hosted Apify MCP (Streamable HTTP, no local clone):

```bash
claude mcp add --transport http cars-com-scraper \
  "https://mcp.apify.com/?actors=benthepythondev/cars-com-scraper" \
  --header "Authorization: Bearer YOUR_APIFY_TOKEN"
```

### Cursor (`configs/cursor.mcp.json`) and Windsurf (`configs/windsurf.mcp.json`)

```json
{
  "mcpServers": {
    "cars-com-scraper": {
      "command": "node",
      "args": ["/ABSOLUTE/PATH/TO/cars-com-scraper-mcp/src/server.mjs"],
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
[mcp_servers.cars-com-scraper]
command = "node"
args = ["/ABSOLUTE/PATH/TO/cars-com-scraper-mcp/src/server.mjs"]

[mcp_servers.cars-com-scraper.env]
APIFY_TOKEN = "YOUR_APIFY_TOKEN"
```

### Python runtime alternative

Replace `"command": "node"` and `"src/server.mjs"` with `"command": "python3"` and `"python/cars_com_mcp.py"` in any config above. Both runtimes expose the exact same four MCP tools and JSON-RPC 2.0 interface.

### OpenAI Responses API and Agents SDK

- Hosted MCP JSON payload: `configs/chatgpt-responses-api.json`
- Python Agents SDK stdio script: `configs/openai-agents-sdk.py`
- Ready-to-run prompts: `prompts.md`

## Live sample output (verified 2026-12-24)

Captured from live Apify run `ixpvdYzkVLotUB0r7` (dataset `OC7loDtIUvzRrjhBP`, build `1.0.59`, input `{"zipCode": "10001", "make": "toyota", "maxListings": 3}`). The complete 3-vehicle JSON dataset is committed in `examples/live-sample-vehicles.json`.

Excerpt from listing `c8f1bfac-9ed4-41eb-8222-6b739f528c31`:

```json
{
  "listing_id": "c8f1bfac-9ed4-41eb-8222-6b739f528c31",
  "title": "USED 2024 Toyota Highlander XLE",
  "year": 2024,
  "make": "Toyota",
  "model_trim": "Highlander XLE",
  "price": 31856,
  "mileage": 62598,
  "stock_type": "used",
  "deal_rating": "great_deal",
  "price_vs_market": 1518,
  "average_market_price": 33374,
  "vin": "5TDKDRBHXRS551762",
  "carfax_one_owner": true,
  "carfax_no_accidents": false,
  "carfax_clean_title": true,
  "flip_score": 77,
  "days_on_market": 79,
  "original_list_price": 35664,
  "price_drop_amount": 3808,
  "dealer": {
    "name": "DCH Honda of Nanuet",
    "rating": 4.4,
    "reviews": 1552,
    "phone": "(855) 760-4293",
    "location": "Nanuet, NY, 10954"
  },
  "url": "https://www.cars.com/vehicledetail/c8f1bfac-9ed4-41eb-8222-6b739f528c31/"
}
```

## Apify pay-per-event pricing

Verified from [Cars.com Scraper on Apify](https://apify.com/benthepythondev/cars-com-scraper) on 2026-12-24:

| Apify Plan | Per Saved Result (`apify-default-dataset-item`) | Per 1,000 Results | Run Start (`apify-actor-start`) |
|---|---|---|---|
| Free | $0.0025 | $2.50 | $0.00005 |
| Bronze | $0.00225 | $2.25 | $0.000045 |
| Silver | $0.002125 | $2.125 | $0.0000425 |
| Gold / Platinum / Diamond | $0.002 | $2.00 | $0.00004 |

A 100-vehicle run on the Free plan costs $0.25005 plus Apify platform compute usage. Pass `maxTotalChargeUsd` on any tool call to cap run spend.

## Frequently asked questions

### What does the 0-100 flip score measure?
The Actor computes a transparent 0-100 arbitrage score from Cars.com deal rating, dollars under market (`price_vs_market`), CARFAX condition flags (clean title, no accidents, one owner), and resale attributes (age, mileage, stock type). Scores of 80-100 indicate strong opportunities, 60-79 good, and 40-59 average.

### Can I scrape a filtered Cars.com search URL from my browser?
Yes. Use `scrape_cars_com_urls` (or pass `listingUrls` to `find_top_flip_deals` or `summarize_vehicle_market`) with up to 20 Cars.com `/vehicledetail/...` or `/shopping/results/?...` links.

### Can I monitor price drops on a schedule without paying for unchanged cars?
Yes. Set `incrementalMode: true` and a unique `incrementalStoreName` per monitor. Subsequent runs return only `NEW` listings and `UPDATED` listings with `changedFields` (such as `["price"]`).

### Are there ready-to-import n8n and Make.com workflows?
Yes. See the companion MIT repository: [benthepythondev00/cars-com-scraper-n8n-make-templates](https://github.com/benthepythondev00/cars-com-scraper-n8n-make-templates).
