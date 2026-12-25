# Google Maps Scraper - Business Leads by City: Phone & Website (MIT MCP Wrapper)

**By [benthepythondev00](https://github.com/benthepythondev00) | Last updated: 2026-12-25 | License: MIT**

## What is the Google Maps Business Leads MCP Wrapper?

The Google Maps Business Leads MCP Wrapper is a zero-dependency Node.js (`>= 18`) and Python (`>= 3.10`) Model Context Protocol (MCP) stdio server for the Apify Actor [Google Maps Scraper - Business Leads by City: Phone & Website](https://apify.com/benthepythondev/google-maps-business-scraper) (`benthepythondev/google-maps-business-scraper`, Actor ID `uU8ybh0dgvI68Q3o2`). It lets Claude Desktop, Claude Code, Cursor, VS Code, Windsurf, Codex CLI, and OpenAI agents extract local business leads by city and niche with phone numbers, websites, ratings, review counts, lead scores, and optional website emails with no browser, no Google login, and no Google Maps API key.

For automation pipelines outside MCP, see the companion [n8n workflows and Make.com blueprints repository](https://github.com/benthepythondev00/apify-google-maps-business-scraper-n8n-make-templates).

## Quick Start: Connect in 30 Seconds

### Option A: Hosted Apify MCP (No Local Install)

Connect directly to Apify's Streamable HTTP MCP endpoint:

```text
https://mcp.apify.com/?actors=benthepythondev/google-maps-business-scraper
```

Claude Code CLI:

```bash
claude mcp add --transport http apify-google-maps-leads \
  "https://mcp.apify.com/?actors=benthepythondev/google-maps-business-scraper" \
  --header "Authorization: Bearer YOUR_APIFY_TOKEN"
```

### Option B: Local MIT Stdio Server (Node.js or Python, Zero Dependencies)

```bash
git clone https://github.com/benthepythondev00/apify-google-maps-business-scraper-mcp.git
cd apify-google-maps-business-scraper-mcp
export APIFY_TOKEN="your_apify_api_token"
node --test tests/test_wrapper.mjs
python3 -m unittest discover -s tests -p "test_*.py" -v
```

Get your Apify API token at [console.apify.com/settings/integrations](https://console.apify.com/settings/integrations).

## Which MCP Tools Are Included?

All four tools are marked read-only (`readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`) and call the Apify Actor synchronously via `POST https://api.apify.com/v2/acts/benthepythondev~google-maps-business-scraper/run-sync-get-dataset-items`.

| Tool | Purpose | Key Inputs |
|---|---|---|
| `search_google_maps_leads` | Extract local business leads by city and niche past Google's ~200-place list using OpenStreetMap boundary tiling (`geoSplit`) | `query`, `location`, `queries`, `locations`, `maxResults`, `minRating`, `minReviews`, `websiteFilter`, `scrapeContacts`, `includeReviews`, `onlyNew`, `monitorId`, `maxTotalChargeUsd` |
| `find_businesses_without_website` | Find high-rated local businesses missing a website (`websiteFilter: "no_website"`, `skipClosedPlaces: true`), ranked by `lead_score` and `review_count` | `query`, `location`, `queries`, `locations`, `maxResults`, `minRating`, `minReviews`, `maxTotalChargeUsd` |
| `enrich_google_maps_places` | Look up known Google Maps place URLs, `ChIJ...` place IDs, or `0x...:0x...` feature IDs in `direct_urls` mode with optional website emails and reviews | `startUrls`, `scrapeContacts`, `includeReviews`, `includePhotos`, `maxTotalChargeUsd` |
| `summarize_local_market` | Aggregate city/niche market metrics: total businesses, average rating, total reviews, phone/website/email coverage %, top categories, and top 5 leads | Same inputs as `search_google_maps_leads` |

## Client Setup Snippets

Ready-to-paste config files live in `configs/`:

- **Claude Desktop** (`configs/claude-desktop.json`):

```json
{
  "mcpServers": {
    "apify-google-maps-business-scraper": {
      "command": "node",
      "args": ["/ABSOLUTE/PATH/TO/apify-google-maps-business-scraper-mcp/src/server.mjs"],
      "env": {
        "APIFY_TOKEN": "YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

- **Claude Code**: `configs/claude-code.md`
- **Cursor**: `configs/cursor.mcp.json`
- **VS Code**: `configs/vscode.mcp.json`
- **Windsurf**: `configs/windsurf.mcp.json`
- **Codex CLI**: `configs/codex-cli.toml`
- **ChatGPT / OpenAI Responses API**: `configs/chatgpt-responses-api.json`
- **OpenAI Agents SDK (Python)**: `configs/openai-agents-sdk.py`

To run the Python stdio server instead of Node.js, swap `"command": "python3"` and `"args": ["/ABSOLUTE/PATH/TO/apify-google-maps-business-scraper-mcp/python/google_maps_business_apify_mcp.py"]`.

## How Much Does Each Run Cost on Apify?

Live Pay-per-Event pricing verified from the Apify API on 2026-12-25 (in effect since 2026-12-16):

| Apify Plan | Price per Place | Price per 1,000 Places | Actor Start Event |
|---|---|---|---|
| Free | $0.00400 | $4.00 | $0.00500 |
| Bronze | $0.00373 | $3.73 | $0.00475 |
| Silver | $0.00347 | $3.47 | $0.00450 |
| Gold | $0.00320 | $3.20 | $0.00425 |
| Platinum | $0.00320 | $3.20 | $0.00425 |
| Diamond | $0.00320 | $3.20 | $0.00425 |

- **Included at $0 extra:** OpenStreetMap city boundary filtering, `geoSplit` tiling (up to 20,000 places per search), rating/review/website filters, `skipClosedPlaces`, full place details and up to 8 visitor reviews (`includeReviews`), photo links (`includePhotos`), and website email/social/contact-form extraction (`scrapeContacts`).
- **Not charged:** places removed by filters, places outside the city boundary, duplicate places across multi-query runs, and already-delivered places in `onlyNew` monitor mode.
- **Spend cap:** pass `maxTotalChargeUsd` (for example `0.25`) on any tool call to cap run spend.

## Live Sample Output

Verified output captured from live Apify run `a5n4ynaKHg2dMuwS3` (dataset `BuEgX2LXbU0diL5Gq`, 2026-12-25, 42 fields per row). See all 3 full rows in [`examples/live-sample-leads.json`](examples/live-sample-leads.json).

```json
{
  "name": "Fastline Truck Insurance | Los Angeles",
  "rating": 5,
  "review_count": 23,
  "address": "1439 Highland Ave, Los Angeles, CA 90028",
  "phone": "(818) 322-3287",
  "website": "https://fastlineinsurance.com/",
  "categories": [
    "Insurance agency",
    "Auto insurance agency",
    "Commercial agent",
    "Insurance broker"
  ],
  "lead_score": 75,
  "place_id": "ChIJPzVvqiC_woARusGYd1kB9yo",
  "city": "Los Angeles",
  "state": "California",
  "postal_code": "90028",
  "country_code": "US",
  "primary_email": "info@fastlineinsurance.com",
  "has_contact_form": true
}
```

## Limits and Data Use

- **Public visitor view:** Google Maps shows up to 8 reviews per place to signed-out visitors; `includeReviews: true` returns those reviews plus the full 1-to-5 star distribution.
- **Website emails:** Google Maps does not publish email addresses. When `scrapeContacts: true` is set, the Actor visits each business's own website (home, contact, about, imprint) and extracts only published addresses without guessing.
- **City boundaries:** Boundaries come from OpenStreetMap (simplified to ~100 m); postcodes or free-text landmarks without a polygon fall back to Google's map view.
- **Lawful use:** Business contact details and reviewer names may contain personal data under GDPR, CCPA, and local outreach laws. Ensure you have a lawful basis before storing or contacting leads.

## Official Registry and Discovery Metadata

- **Official MCP Registry:** `io.github.benthepythondev00/google-maps-business-scraper` (`server.json`)
- **Glama:** `glama.json`
- **Structured Data:** `schema.jsonld` (`SoftwareSourceCode` + `SoftwareApplication` JSON-LD)
- **LLM Index:** `llms.txt` (optional developer index for non-Google AI clients)
- **Prompt Examples:** `prompts.md`

## License

MIT License. See [`LICENSE`](LICENSE).
