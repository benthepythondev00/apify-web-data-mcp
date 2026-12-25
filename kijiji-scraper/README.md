# Kijiji Scraper - Canada Listings Data MCP Wrapper Kit (Apify, MIT)

**Last updated:** 2026-12-25 | **Author:** [benthepythondev00](https://github.com/benthepythondev00) | **License:** MIT | **Actor:** [benthepythondev/kijiji-scraper](https://apify.com/benthepythondev/kijiji-scraper)

## What is the Kijiji Scraper MCP Wrapper Kit?

The Kijiji Scraper MCP Wrapper Kit is an open-source, MIT-licensed, zero-dependency Model Context Protocol (MCP) server in Node.js (18+) and Python (3.10+) for the [Kijiji Scraper - Canada Listings Data](https://apify.com/benthepythondev/kijiji-scraper) Apify Actor (`benthepythondev/kijiji-scraper`, ID `Y9ykd146zm29DbGyh`). It connects Claude, Cursor, VS Code, Windsurf, Codex, and OpenAI Agents directly to live Kijiji.ca Canada listings in CAD with structured rental attributes, coordinates, utilities, amenities, and poster signals.

No Kijiji login is required. You can connect immediately over Apify's managed Streamable HTTP MCP endpoint (`https://mcp.apify.com/?actors=benthepythondev/kijiji-scraper`) or run the local stdio server with zero npm or pip installs.

## Which MCP tools are included?

All 4 tools are read-only (`readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`) and support an optional `maxTotalChargeUsd` spend cap passed directly to Apify.

| Tool | Purpose | Key Inputs |
| --- | --- | --- |
| `search_kijiji_listings` | Fetch normalized Kijiji.ca listings from up to 50 search URLs | `searchUrls`, `maxResults` (1-1000), `maxPages` (1-20), `maxTotalChargeUsd` |
| `filter_kijiji_rentals` | Filter Canadian rentals by CAD budget, bedrooms, pets, utilities, FSBO, organic | `minPriceCad`, `maxPriceCad`, `minBedrooms`, `petFriendlyOnly`, `requiredUtilities`, `ownerOnly`, `excludeTopAds` |
| `find_kijiji_fsbo_leads` | Isolate owner-listed (`ownr`) or professional (`reprofessional`) landlord leads | `forRentBy` (`ownr`, `reprofessional`, `any`), `minImages`, `requireCoordinates` |
| `summarize_kijiji_market` | Compute CAD rent min/median/max, FSBO share, pet-friendly share, utility counts, and top 5 freshest organic listings | `searchUrls`, `maxResults`, `maxPages`, `maxTotalChargeUsd` |

## How do you connect in 60 seconds?

### Option 1: Hosted Apify MCP (Streamable HTTP, zero install)

Endpoint: `https://mcp.apify.com/?actors=benthepythondev/kijiji-scraper` (exposes `benthepythondev--kijiji-scraper`).

```bash
claude mcp add --transport http kijiji-scraper-apify \
  "https://mcp.apify.com/?actors=benthepythondev/kijiji-scraper" \
  --header "Authorization: Bearer $APIFY_TOKEN"
```

### Option 2: Local MIT Stdio Server (Node.js 18+ or Python 3.10+, zero dependencies)

```bash
git clone https://github.com/benthepythondev00/apify-kijiji-scraper-mcp.git
cd apify-kijiji-scraper-mcp
export APIFY_TOKEN="apify_api_..."

# Node.js stdio server
node ./src/server.mjs

# Or Python stdio server
python3 ./python/kijiji_apify_mcp.py
```

Copy-paste configs for 8 clients live in `configs/`:
- `configs/claude-desktop.json`
- `configs/claude-code.md`
- `configs/cursor.mcp.json`
- `configs/vscode.mcp.json`
- `configs/windsurf.mcp.json`
- `configs/codex-cli.toml`
- `configs/chatgpt-responses-api.json`
- `configs/openai-agents-sdk.py`

See `prompts.md` for copy-paste test prompts.

## What does live Kijiji Scraper output look like?

Captured from live Apify run `AekC5DcEkxpjo0FTw` (2026-12-11, dataset `pmQPA4kXOpiVA3Qoz`) on `https://www.kijiji.ca/b-apartments-condos/city-of-toronto/c37l1700273` (full 3-item sample in `examples/live-sample-listings.json`):

```json
{
  "id": "1747377799",
  "title": "Bright studio apartment with parking ",
  "url": "https://www.kijiji.ca/v-apartments-condos/city-of-toronto/bright-studio-apartment-with-parking/1747377799",
  "category_id": 37,
  "price": 1300,
  "price_type": "FIXED",
  "currency": "CAD",
  "location_name": "City of Toronto",
  "address": "Droxford Ave, Scarborough, ON, M1R2C7",
  "nearest_intersections": ["Warden Avenue", "Sherwood Avenue"],
  "latitude": 43.74266,
  "longitude": -79.2918,
  "bedrooms": "0",
  "bathrooms": 1,
  "unit_type": "basement-apartment",
  "for_rent_by": "ownr",
  "parking_spots": "1",
  "pets_allowed": "limited",
  "agreement_type": "one-year",
  "utilities": { "heat": false, "hydro": false, "water": false, "internet": false, "cable_tv": false },
  "amenities": { "balcony": false, "yard": false, "elevator": false, "laundry_in_building": false, "wheelchair_accessible": false },
  "poster_id": "1005240455",
  "poster_verified": false,
  "ad_source": "ORGANIC",
  "is_top_ad": false,
  "image_count": 9,
  "activation_date": "2026-12-11T23:06:03.000Z",
  "sorting_date": "2026-12-11T23:06:03.000Z"
}
```

## How much does Kijiji Scraper cost on Apify?

Live pay-per-event pricing verified from the Apify API on 2026-12-25 (30-day public run record: 27 succeeded, 0 failed):

| Apify Plan | Price per Listing | Cost per 1,000 Listings | Actor Start Fee |
| --- | --- | --- | --- |
| Free | $0.003 | $3.00 | $0.00005 |
| Bronze | $0.0027 | $2.70 | $0.000045 |
| Silver | $0.00255 | $2.55 | $0.0000425 |
| Gold | $0.0024 | $2.40 | $0.00004 |

Get your token at [Apify Integrations](https://console.apify.com/settings/integrations) and inspect the Actor at [apify.com/benthepythondev/kijiji-scraper](https://apify.com/benthepythondev/kijiji-scraper).

## How do you run the offline test suite?

```bash
node --test tests/test_wrapper.mjs
python3 -m unittest discover -s tests -p "test_*.py" -v
```

## Related Resources

- [Apify Actor Store Page](https://apify.com/benthepythondev/kijiji-scraper)
- [n8n Workflows & Make.com Blueprints for Kijiji Scraper](https://github.com/benthepythondev00/apify-kijiji-scraper-n8n-make-templates)
- [Apify MCP Documentation](https://docs.apify.com/platform/integrations/mcp)
