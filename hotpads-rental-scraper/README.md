# Hotpads Scraper MCP Wrapper Kit for Apify (MIT)

Hotpads Scraper MCP is an open-source, MIT-licensed Model Context Protocol (MCP) stdio wrapper and hosted MCP configuration kit for the [Hotpads Scraper - Apartments & Rentals with Filters](https://apify.com/benthepythondev/hotpads-rental-scraper) Actor on Apify. It connects Claude Desktop, Claude Code, Cursor, VS Code, Windsurf, Codex CLI, and OpenAI Agents SDK to live US HotPads rental listings (39 structured fields per row, newest-first sorting, direct URL detail enrichment, pet policy, schools, and 0-100 lead scores) without a headless browser, proxy pool, or HotPads login.

- **Runtimes:** Zero-dependency Node.js (`>= 18`, `src/server.mjs`) and Python (`>= 3.10`, `python/hotpads_apify_mcp.py`)
- **Apify Actor:** [benthepythondev/hotpads-rental-scraper](https://apify.com/benthepythondev/hotpads-rental-scraper) (Actor ID `yYUkljBV3uocifKJ6`, 4,855 total runs, 37 total users, 4/4 succeeded in the last 30 days, build `1.0.36`)
- **Hosted Apify MCP:** `https://mcp.apify.com/?actors=benthepythondev/hotpads-rental-scraper` (tool `benthepythondev--hotpads-rental-scraper`)
- **REST Endpoint:** `POST https://api.apify.com/v2/acts/benthepythondev~hotpads-rental-scraper/run-sync-get-dataset-items?clean=true&format=json`
- **Companion templates:** [n8n and Make.com workflow templates](https://github.com/benthepythondev00/apify-hotpads-scraper-n8n-make-templates)
- **License:** MIT (`LICENSE`)
- **Author:** [benthepythondev00](https://github.com/benthepythondev00)
- **Last verified:** 2026-12-25 (live Apify run `dfmex7pnZ0R8v9w7N`, dataset `BCjLqrjBNThGeE9Pe`, 3 San Francisco apartments, 39 fields per row)

## Why use this instead of building a custom HotPads scraper?

| Requirement | DIY HotPads Scraper | Hotpads Scraper on Apify |
|---|---|---|
| Browser and proxies | Headless browser, residential proxies, React payload maintenance | Handled inside the Apify Actor runtime; authenticate only with `APIFY_TOKEN` |
| Structured rental fields | Custom extraction for rent ranges, beds, baths, sqft, and coordinates | 39 flat fields including `price_min`, `price_max`, `beds_min`, `baths_min`, `sqft_min`, `listed_at`, `available_date`, `is_verified`, `units_available`, `phone`, `lead_score` |
| Detail-page enrichment | Separate listing-page crawler for pet fees and school ratings | Built-in `includeDetails: true` or `mode: "direct_urls"` returning `pet_policy` and `schools` |
| New-listing monitoring | Maintain custom sort and timestamp parsing | Built-in `sortBy: "newest"` with ISO `listed_at` timestamps on every row |
| Cost control | Uncapped proxy and browser compute bills | Pay-per-event pricing with optional `maxTotalChargeUsd` spend cap per call |

This project is an independent open-source wrapper and is not affiliated with HotPads or Zillow.

## What tools does this MCP server provide?

All four tools are read-only (`readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: true`).

| Tool | Purpose | Key arguments |
|---|---|---|
| `search_hotpads_rentals` | Search US HotPads apartments, houses, condos, townhomes, or rooms with all 39 raw fields | `location`, `propertyType`, `minPrice`, `maxPrice`, `minBeds`, `maxBeds`, `petsAllowed`, `sortBy`, `maxListings`, `includeDetails`, `maxTotalChargeUsd` |
| `get_hotpads_listing_details` | Enrich up to 20 direct HotPads `/pad` or `/building` URLs in `direct_urls` mode | `listingUrls`, `includePhotos`, `maxTotalChargeUsd` |
| `find_top_hotpads_leads` | Filter and rank rentals by 0-100 `lead_score`, `verifiedOnly`, `requirePhone`, `specialOfferOnly`, and `minUnitsAvailable` | `location`, `propertyType`, `minLeadScore`, `verifiedOnly`, `requirePhone`, `specialOfferOnly`, `minUnitsAvailable` |
| `summarize_hotpads_market` | Aggregate min/median/max rent, verified share, phone share, total available units, ZIP counts, newest `listed_at`, and top 5 leads | `location`, `propertyType`, `minPrice`, `maxPrice`, `minBeds`, `maxBeds`, `petsAllowed` |

## Quick start (2 minutes)

1. Get your Apify API token from [Apify Console Integrations](https://console.apify.com/settings/integrations) and review the Actor on [Apify Store](https://apify.com/benthepythondev/hotpads-rental-scraper).
2. Clone this repository (no `npm install` or `pip install` needed):

```bash
git clone https://github.com/benthepythondev00/apify-hotpads-scraper-mcp.git
cd apify-hotpads-scraper-mcp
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
    "apify-hotpads": {
      "url": "https://mcp.apify.com/?actors=benthepythondev/hotpads-rental-scraper",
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
    "apify-hotpads-scraper": {
      "command": "node",
      "args": ["/ABSOLUTE/PATH/TO/apify-hotpads-scraper-mcp/src/server.mjs"],
      "env": {
        "APIFY_TOKEN": "YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

### Claude Code (`configs/claude-code.md`)

```bash
claude mcp add apify-hotpads-scraper \
  -e APIFY_TOKEN=YOUR_APIFY_TOKEN \
  -- node "/ABSOLUTE/PATH/TO/apify-hotpads-scraper-mcp/src/server.mjs"
```

### Cursor (`configs/cursor.mcp.json`) and Windsurf (`configs/windsurf.mcp.json`)

```json
{
  "mcpServers": {
    "apify-hotpads-scraper": {
      "command": "node",
      "args": ["/ABSOLUTE/PATH/TO/apify-hotpads-scraper-mcp/src/server.mjs"],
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
[mcp_servers.apify-hotpads-scraper]
command = "node"
args = ["/ABSOLUTE/PATH/TO/apify-hotpads-scraper-mcp/src/server.mjs"]

[mcp_servers.apify-hotpads-scraper.env]
APIFY_TOKEN = "YOUR_APIFY_TOKEN"
```

### Python runtime alternative

Replace `"command": "node"` and `"src/server.mjs"` with `"command": "python3"` and `"python/hotpads_apify_mcp.py"` in any config above. Both runtimes expose the exact same four MCP tools and JSON-RPC 2.0 interface.

### OpenAI Responses API and Agents SDK

- Remote MCP config: `configs/chatgpt-responses-api.json`
- Python Agents SDK stdio script: `configs/openai-agents-sdk.py`
- Ready-to-run prompts: `prompts.md`

## Live sample output (verified 2026-12-25)

The full 3-listing JSON dataset from Apify run `dfmex7pnZ0R8v9w7N` (dataset `BCjLqrjBNThGeE9Pe`, build `1.0.36`) is committed in `examples/live-sample-listings.json`. Request payload:

```json
{
  "mode": "search",
  "location": "san-francisco-ca",
  "propertyType": "apartments-for-rent",
  "petsAllowed": "",
  "sortBy": "best_match",
  "maxListings": 3,
  "includeDetails": false,
  "includePhotos": true
}
```

Excerpt from listing `247c6u5`:

```json
{
  "source": "hotpads.com",
  "listing_id": "247c6u5",
  "name": "The Landing",
  "address": "1395 22nd St, San Francisco, CA 94107",
  "city": "San Francisco",
  "state": "CA",
  "zipcode": "94107",
  "price_min": 4984,
  "price_max": 15000,
  "beds_min": 1,
  "beds_max": 3,
  "baths_min": 1,
  "sqft_min": 529,
  "is_verified": true,
  "units_available": 5,
  "phone": "1-562-837-2096",
  "listed_at": "2024-11-19T22:22:49.359000+00:00",
  "lead_score": 60,
  "url": "https://hotpads.com/the-landing-san-francisco-ca-94107-247c6u5/pad"
}
```

## Apify pay-per-event pricing

Verified from [Hotpads Scraper on Apify](https://apify.com/benthepythondev/hotpads-rental-scraper) on 2026-12-25:

| Apify Plan | Per Saved Listing (`apify-default-dataset-item`) | Per 1,000 Listings | Run Start (`apify-actor-start`, per GB) |
|---|---|---|---|
| Free | $0.01 | $10.00 | $0.00005 |
| Bronze | $0.009 | $9.00 | $0.000045 |
| Silver | $0.0085 | $8.50 | $0.0000425 |
| Gold | $0.008 | $8.00 | $0.00004 |
| Platinum | $0.0075 | $7.50 | $0.0000375 |
| Diamond | $0.007 | $7.00 | $0.000035 |

## Frequently asked questions

### Does this MCP server require a HotPads login or proxy pool?
No. Authentication uses your Apify API token (`APIFY_TOKEN`). The Apify Actor handles proxy routing and structured extraction.

### How do I get pet fees, nearby schools, and move-in dates?
Set `includeDetails: true` on `search_hotpads_rentals`, or pass direct HotPads URLs to `get_hotpads_listing_details` (`mode: "direct_urls"`). That opens each listing page and populates `pet_policy`, `schools`, `available_date`, baths, square footage, amenities, description, and phone where HotPads publishes them.

### How do I cap Apify spend per MCP tool call?
Pass `maxTotalChargeUsd` (for example `0.25`) on any tool call. The wrapper forwards it as the `maxTotalChargeUsd` query parameter on the Apify synchronous run endpoint.
