# Rent.com Scraper - Apartment & Rental Listings MCP Wrapper Kit (Apify)

**Rent.com Scraper MCP** is an open-source, MIT-licensed, zero-dependency Node.js (`>= 18`) and Python (`>= 3.10`) Model Context Protocol (MCP) stdio wrapper for the live [Rent.com Scraper - Apartment & Rental Listings](https://apify.com/benthepythondev/rent-com-scraper) Actor on Apify. It gives Claude Desktop, Claude Code, Cursor, VS Code, Windsurf, Codex CLI, and OpenAI Agents direct read-only access to US apartment, house, condo, and townhome listings on Rent.com with contact phone numbers, photos, and 0-100 value scoring.

Last verified: **2026-12-25** | Actor build: **1.0.17** | License: **MIT** | Author: [benthepythondev00](https://github.com/benthepythondev00)

## Quick links

- **Apify Actor page (pricing, schema, runs):** https://apify.com/benthepythondev/rent-com-scraper
- **Hosted Apify MCP (Streamable HTTP, no local install):** `https://mcp.apify.com/?actors=benthepythondev/rent-com-scraper`
- **Official MCP Registry ID:** `io.github.benthepythondev00/rent-com-scraper`
- **Companion n8n and Make.com templates:** https://github.com/benthepythondev00/apify-rent-com-scraper-n8n-make-templates

## What tools does this MCP server expose?

Every tool is read-only (`readOnlyHint: true`, `destructiveHint: false`) and supports an optional `maxTotalChargeUsd` spend cap passed to Apify.

| Tool | Purpose | Key inputs |
|---|---|---|
| `search_rent_com_listings` | Search US rental listings on Rent.com by city and state with property, price, bed, sqft, and pet filters | `location`, `propertyType`, `minPrice`, `maxPrice`, `minBeds`, `maxBeds`, `petsAllowed`, `minSqft`, `maxListings`, `includePhotos`, `maxTotalChargeUsd` |
| `scrape_rent_com_urls` | Scrape specific Rent.com listing pages in `direct_urls` mode for bathrooms, description, amenities, phone, and up to 20 photos | `listingUrls`, `includePhotos`, `maxTotalChargeUsd` |
| `find_best_value_rent_com_listings` | Filter and rank Rent.com listings by 0-100 `value_score` descending (tie-broken by lowest monthly rent) | All search inputs plus `minValueScore`, `requirePhone`, `requirePhotos` |
| `summarize_rent_com_market` | Compute city rental benchmarks (min, median, max monthly rent), average `value_score`, phone/photo share, bedroom mix, and top 5 units | All search inputs |

## Quick start (2 minutes)

### Option 1: Hosted Apify MCP (zero local install)

Point any Streamable HTTP MCP client at:

```text
https://mcp.apify.com/?actors=benthepythondev/rent-com-scraper
```

Send header `Authorization: Bearer <YOUR_APIFY_TOKEN>` (get a token at https://console.apify.com/settings/integrations). The hosted server exposes `benthepythondev--rent-com-scraper` directly.

### Option 2: Local Node.js or Python stdio MCP server (MIT, zero dependencies)

```bash
git clone https://github.com/benthepythondev00/apify-rent-com-scraper-mcp.git
cd apify-rent-com-scraper-mcp
export APIFY_TOKEN="your_apify_api_token"

# Run Node.js stdio server (Node >= 18)
node src/server.mjs

# Or run Python stdio server (Python >= 3.10)
python3 python/rent_com_apify_mcp.py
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
    "apify-rent-com-scraper": {
      "command": "node",
      "args": ["/ABSOLUTE/PATH/TO/apify-rent-com-scraper-mcp/src/server.mjs"],
      "env": {
        "APIFY_TOKEN": "YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

### Claude Code CLI

```bash
claude mcp add apify-rent-com-scraper \
  -e APIFY_TOKEN=YOUR_APIFY_TOKEN \
  -- node "/ABSOLUTE/PATH/TO/apify-rent-com-scraper-mcp/src/server.mjs"
```

## Live sample output (verified 2026-12-25)

The full 3-listing sample in [`examples/live-sample-listings.json`](examples/live-sample-listings.json) was captured directly from public Apify run `nJdLyMyJBIESJJN7R` (dataset `OMqWh2UXcT0rDFQBw`, `location: "San Francisco, CA"`, `propertyType: "apartments"`):

```json
{
  "url": "https://www.rent.com/apartment/555-ofarrell-street-san-francisco-ca-lc6830231",
  "source": "rent.com",
  "scraped_at": "2026-12-11T23:17:22.074465",
  "price": 1895,
  "price_text": "$1,895",
  "bedrooms": 0,
  "address": "555 Ofarrell St, San Francisco, CA 94102",
  "property_name": "Elevator  •  Laundry  •  Smoke Free",
  "availability": "",
  "phone": "(628) 276-1238",
  "photos": [
    "https://i.rent.com/t_3x2_fixed_webp_lg/ea3f38118bd95a435ad5a6062dc4744c"
  ],
  "value_score": 68
}
```

Detail-page runs (`scrape_rent_com_urls`) additionally return `bathrooms`, `description`, an `amenities` list, and up to 20 `photos`.

## Apify pay-per-event pricing

The MCP wrapper itself is free and MIT-licensed. Runs execute on your Apify account using the Actor's pay-per-event pricing (verified 2026-12-25 on [apify.com/benthepythondev/rent-com-scraper](https://apify.com/benthepythondev/rent-com-scraper)):

| Apify plan tier | Price per saved listing | Price per 1,000 listings | Actor start fee |
|---|---|---|---|
| Free | $0.02 | $20.00 | $0.00005 |
| Bronze | $0.018 | $18.00 | $0.000045 |
| Silver | $0.017 | $17.00 | $0.0000425 |
| Gold | $0.016 | $16.00 | $0.00004 |

## Frequently asked questions

### Does Rent.com offer an official public listings API?
No. Rent.com does not publish a public rental listings API. This MCP wrapper calls the live [Rent.com Scraper - Apartment & Rental Listings](https://apify.com/benthepythondev/rent-com-scraper) Apify Actor over Apify's synchronous REST API.

### What locations and property types are supported?
Pass any US city and state in `City, ST` format (for example `San Francisco, CA`, `Austin, TX`, `New York, NY`) with `propertyType` set to `apartments`, `houses`, `condos`, or `townhomes`.

### How do I cap spending per tool call?
Pass `maxTotalChargeUsd` (for example `0.25`) alongside `maxListings`. The wrapper forwards `maxTotalChargeUsd` as a query parameter to Apify's synchronous run endpoint.

## Run tests offline

```bash
node --test tests/test_wrapper.mjs
python3 -m unittest discover -s tests -p "test_*.py" -v
```

## License

MIT License. See [LICENSE](LICENSE).
