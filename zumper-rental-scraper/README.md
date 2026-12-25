# Zumper Scraper: Rental Listings & Rent Drop Monitor MCP Wrapper Kit (Apify)

**Zumper Scraper: Rental Listings & Rent Drop Monitor MCP** is an open-source, MIT-licensed, zero-dependency Node.js (`>= 18`) and Python (`>= 3.10`) Model Context Protocol (MCP) stdio wrapper for the live [Zumper Scraper: Rental Listings & Rent Drop Monitor](https://apify.com/benthepythondev/zumper-rental-scraper) Actor on Apify. It gives Claude Desktop, Claude Code, Cursor, VS Code, Windsurf, Codex CLI, and OpenAI Agents direct read-only access to US apartment and house rentals plus stateful rent-drop monitoring (`3,004 / 3,005` succeeded runs in the 30 days to 2026-12-25 on Apify Store).

Last verified: **2026-12-25** | Actor build: **1.1.80** | License: **MIT** | Author: [benthepythondev00](https://github.com/benthepythondev00)

## Quick links

- **Apify Actor page (pricing, schema, runs):** https://apify.com/benthepythondev/zumper-rental-scraper
- **Hosted Apify MCP (Streamable HTTP, no local install):** `https://mcp.apify.com/?actors=benthepythondev/zumper-rental-scraper`
- **Official MCP Registry ID:** `io.github.benthepythondev00/zumper-rental-scraper`
- **Companion n8n and Make.com templates:** https://github.com/benthepythondev00/apify-zumper-rental-scraper-n8n-make-templates

## What tools does this MCP server expose?

Every tool is read-only (`readOnlyHint: true`, `destructiveHint: false`) and supports an optional `maxTotalChargeUsd` spend cap passed to Apify.

| Tool | Purpose | Key inputs |
|---|---|---|
| `search_zumper_rentals` | Search US Zumper rentals across one or more city slugs | `locations`, `propertyType`, `minPrice`, `maxPrice`, `minBeds`, `maxBeds`, `airbnbFriendly`, `maxListings`, `maxPages`, `includePhotos`, `useApifyProxy`, `maxTotalChargeUsd` |
| `monitor_zumper_rent_drops` | Run stateful Rent Drop Monitor mode (`onlyChanges: true`, `onlyPriceDrops: true` by default) to return only rent cuts with `previous_price_min`, `price_change_amount`, `price_change_percent`, and `days_since_last_change` | All search inputs plus `onlyPriceDrops`, `monitorId`, `firstRunMode` (`emitAll` or `seedOnly`), `resetState` |
| `find_top_zumper_leads` | Filter and rank listings by 0-100 `lead_score`, leasing phone presence, pet policy, and no-fee status | All search inputs plus `minLeadScore`, `requirePhone`, `petFriendlyOnly`, `noFeesOnly` |
| `summarize_zumper_market` | Compute city/neighborhood rent benchmarks (min, median, max), phone share, pet-friendly share, and top 5 leads | All search inputs |

## Quick start (2 minutes)

### Option 1: Hosted Apify MCP (zero local install)

Point any Streamable HTTP MCP client at:

```text
https://mcp.apify.com/?actors=benthepythondev/zumper-rental-scraper
```

Send header `Authorization: Bearer <YOUR_APIFY_TOKEN>` (get a token at https://console.apify.com/settings/integrations). The hosted server exposes `benthepythondev--zumper-rental-scraper` directly.

### Option 2: Local Node.js or Python stdio MCP server (MIT, zero dependencies)

```bash
git clone https://github.com/benthepythondev00/apify-zumper-rental-scraper-mcp.git
cd apify-zumper-rental-scraper-mcp
export APIFY_TOKEN="your_apify_api_token"

# Run Node.js stdio server (Node >= 18)
node src/server.mjs

# Or run Python stdio server (Python >= 3.10)
python3 python/zumper_apify_mcp.py
```

No `npm install` or `pip install` is required. Both servers use only built-in standard libraries (`node:readline` + global `fetch` in Node.js; `urllib.request` + `json` + `statistics` in Python).

## Copy-paste client configs

Ready-to-use configuration files are included in `configs/`:

| Client | Config file | Transport |
|---|---|---|
| Claude Desktop | `configs/claude-desktop.json` | Local stdio |
| Claude Code CLI | `configs/claude-code.md` | Local stdio or Hosted HTTP |
| Cursor | `configs/cursor.mcp.json` | Local stdio |
| VS Code Copilot | `configs/vscode.mcp.json` | Local stdio (secret prompt) |
| Windsurf | `configs/windsurf.mcp.json` | Local stdio |
| OpenAI Codex CLI | `configs/codex-cli.toml` | Local stdio |
| ChatGPT Responses API | `configs/chatgpt-responses-api.json` | Hosted Streamable HTTP |
| OpenAI Agents SDK | `configs/openai-agents-sdk.py` | Local stdio |

### Claude Desktop (`claude_desktop_config.json`)

```json
{
  "mcpServers": {
    "apify-zumper-rental-scraper": {
      "command": "node",
      "args": ["/ABSOLUTE/PATH/TO/apify-zumper-rental-scraper-mcp/src/server.mjs"],
      "env": {
        "APIFY_TOKEN": "YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

### Claude Code CLI

```bash
claude mcp add apify-zumper-rental-scraper \
  -e APIFY_TOKEN=YOUR_APIFY_TOKEN \
  -- node "/ABSOLUTE/PATH/TO/apify-zumper-rental-scraper-mcp/src/server.mjs"
```

## Live sample output (verified 2026-12-25)

The full 3-listing sample in [`examples/live-sample-listings.json`](examples/live-sample-listings.json) was captured directly from public Apify run `ugdj6BcQmWxzlCWQa` (dataset `A3tnUpxhMBhvyusGD`, build `1.1.80`, `location: "austin-tx"`, `propertyType: "apartments-for-rent"`):

```json
{
  "source": "zumper.com",
  "scraped_at": "2026-12-25T08:10:05.925351+00:00",
  "listing_id": 63223586,
  "url": "https://www.zumper.com/apartment-buildings/p1503505/seabrook-square-mlk-austin-tx",
  "name": "Seabrook Square",
  "address": "3515 Manor Rd, Austin, TX 78723",
  "city": "Austin",
  "state": "TX",
  "zipcode": "78723",
  "neighborhood": "MLK",
  "price_min": 1206,
  "price_max": 1932,
  "beds_min": 0,
  "beds_max": 4,
  "baths_min": 1,
  "baths_max": 2,
  "rating": 9.9,
  "property_type": "Apartment",
  "pets_allowed": ["Cats", "Dogs"],
  "phone": "(737) 232-7079",
  "agent_name": "Seabrook Square",
  "brokerage_name": "AOG Living",
  "has_fees": true,
  "image_count": 10,
  "lead_score": 79
}
```

In Rent Drop Monitor mode (`monitor_zumper_rent_drops`), rows also include `change_type` (`new`, `price_changed`, or `details_changed`), `monitor_id`, `first_seen_at`, `detected_at`, `days_since_last_change`, `previous_price_min`, `previous_price_max`, `price_change_amount`, and `price_change_percent`.

## Apify pay-per-event pricing

The MCP wrapper itself is free and MIT-licensed. Runs execute on your Apify account using the Actor's pay-per-event pricing (verified 2026-12-25 on [apify.com/benthepythondev/zumper-rental-scraper](https://apify.com/benthepythondev/zumper-rental-scraper)):

| Apify plan tier | Price per returned listing | Contact phone event (when present) | Actor start fee |
|---|---|---|---|
| Free | $0.015 ($15.00/1k) | $0.01 | $0.00005 |
| Bronze | $0.0135 ($13.50/1k) | $0.009 | $0.000045 |
| Silver | $0.01275 ($12.75/1k) | $0.0085 | $0.0000425 |
| Gold | $0.012 ($12.00/1k) | $0.008 | $0.00004 |

In Rent Drop Monitor mode (`onlyChanges: true`, `onlyPriceDrops: true`), unchanged listings stay out of the dataset and charge $0.

## Frequently asked questions

### Does Zumper have an official public API?
No. Zumper does not publish a public developer API for rental listings or rent-drop histories. This MCP wrapper calls the live [Zumper Scraper: Rental Listings & Rent Drop Monitor](https://apify.com/benthepythondev/zumper-rental-scraper) Apify Actor over Apify's REST API.

### Which cities and property types are supported?
Any US Zumper city slug in `city-state` format, such as `austin-tx`, `san-francisco-ca`, `new-york-ny`, `denver-co`, `miami-fl`, and `chicago-il` (up to 50 city slugs per call). Supported `propertyType` values are `apartments-for-rent`, `houses-for-rent`, `condos-for-rent`, `townhomes-for-rent`, and `rooms-for-rent`, plus `airbnbFriendly: true`.

### How do I cap spending per tool call?
Pass `maxTotalChargeUsd` (for example `0.25`) alongside `maxListings`. The wrapper forwards `maxTotalChargeUsd` as a query parameter to Apify's synchronous run endpoint.

## Run tests offline

```bash
node --test tests/test_wrapper.mjs
python3 -m unittest discover -s tests -p "test_*.py" -v
```

## License

MIT License. See [LICENSE](LICENSE).
