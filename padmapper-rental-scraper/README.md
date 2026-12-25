# PadMapper Rental Scraper + Rent Change Monitor MCP Wrapper Kit (Apify)

**PadMapper Rental Scraper + Rent Change Monitor MCP** is an open-source, MIT-licensed, zero-dependency Node.js (`>= 18`) and Python (`>= 3.10`) Model Context Protocol (MCP) stdio wrapper for the live [PadMapper Rental Scraper + Rent Change Monitor](https://apify.com/benthepythondev/padmapper-rental-scraper) Actor on Apify. It gives Claude Desktop, Claude Code, Cursor, VS Code, Windsurf, Codex CLI, and OpenAI Agents direct read-only access to US and Canadian rental listings and stateful asking-rent change monitoring.

Last verified: **2026-12-25** | Actor build: **1.0.23** | License: **MIT** | Author: [benthepythondev00](https://github.com/benthepythondev00)

## Quick links

- **Apify Actor page (pricing, schema, runs):** https://apify.com/benthepythondev/padmapper-rental-scraper
- **Hosted Apify MCP (Streamable HTTP, no local install):** `https://mcp.apify.com/?actors=benthepythondev/padmapper-rental-scraper`
- **Official MCP Registry ID:** `io.github.benthepythondev00/padmapper-rental-scraper`
- **Companion n8n and Make.com templates:** https://github.com/benthepythondev00/apify-padmapper-rental-scraper-n8n-make-templates

## What tools does this MCP server expose?

Every tool is read-only (`readOnlyHint: true`, `destructiveHint: false`) and supports an optional `maxTotalChargeUsd` spend cap passed to Apify.

| Tool | Purpose | Key inputs |
|---|---|---|
| `search_padmapper_rentals` | Search US and Canadian PadMapper rentals across one or more city slugs | `locations`, `propertyType`, `minPrice`, `maxPrice`, `minBeds`, `maxBeds`, `maxListings`, `maxPages`, `includePhotos`, `useApifyProxy`, `maxTotalChargeUsd` |
| `monitor_padmapper_rent_changes` | Run stateful Rent Change Monitor mode (`onlyChanges: true`) to return only new listings, rent drops/hikes, or detail changes | All search inputs plus `monitorId`, `firstRunMode` (`emitAll` or `seedOnly`), `resetState` |
| `find_top_padmapper_leads` | Filter and rank listings by 0-100 `lead_score`, contact phone presence, pet policy, and no-fee status | All search inputs plus `minLeadScore`, `requirePhone`, `petFriendlyOnly`, `noFeesOnly` |
| `summarize_padmapper_market` | Compute city/neighborhood rent benchmarks (min, median, max), phone share, pet-friendly share, and top 5 leads | All search inputs |

## Quick start (2 minutes)

### Option 1: Hosted Apify MCP (zero local install)

Point any Streamable HTTP MCP client at:

```text
https://mcp.apify.com/?actors=benthepythondev/padmapper-rental-scraper
```

Send header `Authorization: Bearer <YOUR_APIFY_TOKEN>` (get a token at https://console.apify.com/settings/integrations). The hosted server exposes `benthepythondev--padmapper-rental-scraper` directly.

### Option 2: Local Node.js or Python stdio MCP server (MIT, zero dependencies)

```bash
git clone https://github.com/benthepythondev00/apify-padmapper-rental-scraper-mcp.git
cd apify-padmapper-rental-scraper-mcp
export APIFY_TOKEN="your_apify_api_token"

# Run Node.js stdio server (Node >= 18)
node src/server.mjs

# Or run Python stdio server (Python >= 3.10)
python3 python/padmapper_apify_mcp.py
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
    "apify-padmapper-rental-scraper": {
      "command": "node",
      "args": ["/ABSOLUTE/PATH/TO/apify-padmapper-rental-scraper-mcp/src/server.mjs"],
      "env": {
        "APIFY_TOKEN": "YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

### Claude Code CLI

```bash
claude mcp add apify-padmapper-rental-scraper \
  -e APIFY_TOKEN=YOUR_APIFY_TOKEN \
  -- node "/ABSOLUTE/PATH/TO/apify-padmapper-rental-scraper-mcp/src/server.mjs"
```

## Live sample output (verified 2026-12-25)

The full 3-listing sample in [`examples/live-sample-listings.json`](examples/live-sample-listings.json) was captured directly from public Apify run `ciDgqnpH41U4ODWrf` (dataset `wrWvq0yuvcyslKogB`, build `1.0.23`, `locations: ["san-francisco-ca"]`, `propertyType: "apartments"`):

```json
{
  "source": "padmapper.com",
  "scraped_at": "2026-12-25T04:12:18.635713+00:00",
  "listing_id": 58575010,
  "url": "https://www.padmapper.com/buildings/1717500/blueground-san-francisco-apartments-at-149-san-francisco-new-montgomery-st-san-francisco-ca-94105",
  "name": "Blueground San Francisco",
  "address": "149 San Francisco New Montgomery St #1163, San Francisco, CA 94105",
  "city": "San Francisco",
  "state": "CA",
  "zipcode": "94105",
  "neighborhood": "SOMA",
  "price_min": 2890,
  "price_max": 11200,
  "beds_min": 0,
  "beds_max": 2,
  "baths_min": 1,
  "baths_max": 2,
  "property_type": "Apartment",
  "pets_allowed": ["Cats", "Dogs"],
  "phone": "(415) 964-3025",
  "agent_name": "Blueground Us",
  "brokerage_name": "BLUEGROUND",
  "has_fees": false,
  "image_count": 10,
  "lead_score": 46
}
```

In Rent Change Monitor mode (`monitor_padmapper_rent_changes`), rows also include `change_type` (`new`, `price_changed`, or `details_changed`), `monitor_id`, `first_seen_at`, `detected_at`, `previous_price_min`, `previous_price_max`, `price_change_amount`, and `price_change_percent`.

## Apify pay-per-event pricing

The MCP wrapper itself is free and MIT-licensed. Runs execute on your Apify account using the Actor's pay-per-event pricing (verified 2026-12-25 on [apify.com/benthepythondev/padmapper-rental-scraper](https://apify.com/benthepythondev/padmapper-rental-scraper)):

| Apify plan tier | Price per saved listing | Price per 1,000 listings | Actor start fee |
|---|---|---|---|
| Free | $0.005 | $5.00 | $0.00005 |
| Bronze | $0.0045 | $4.50 | $0.000045 |
| Silver | $0.00425 | $4.25 | $0.0000425 |
| Gold | $0.004 | $4.00 | $0.00004 |

In Rent Change Monitor mode (`onlyChanges: true`), unchanged listings are not written to the dataset and are not charged.

## Frequently asked questions

### Does PadMapper have an official public API?
No. PadMapper does not publish a public rental listings API. This MCP wrapper calls the live [PadMapper Rental Scraper + Rent Change Monitor](https://apify.com/benthepythondev/padmapper-rental-scraper) Apify Actor over Apify's REST API.

### Which cities are supported?
Any US or Canadian PadMapper city slug in `city-state` or `city-province` format, such as `san-francisco-ca`, `austin-tx`, `new-york-ny`, `chicago-il`, `toronto-on`, and `vancouver-bc`. Up to 50 city slugs can be passed in a single `locations` array.

### How do I cap spending per tool call?
Pass `maxTotalChargeUsd` (for example `0.15`) alongside `maxListings`. The wrapper forwards `maxTotalChargeUsd` as a query parameter to Apify's synchronous run endpoint.

## Run tests offline

```bash
node --test tests/test_wrapper.mjs
python3 -m unittest discover -s tests -p "test_*.py" -v
```

## License

MIT License. See [LICENSE](LICENSE).
