# Google Maps Email Extractor - Emails, Phones & Social Links (MIT MCP Wrapper)

**By [benthepythondev00](https://github.com/benthepythondev00) | Last updated: 2026-12-25 | License: MIT**

## What Is the Google Maps Email Extractor MCP Wrapper?

The Google Maps Email Extractor MCP Wrapper is a zero-dependency Node.js (`>= 18`) and Python (`>= 3.10`) Model Context Protocol (MCP) stdio server for the Apify Actor [Google Maps Email Extractor - Emails, Phones & Social Links](https://apify.com/benthepythondev/google-maps-email-scraper) (`benthepythondev/google-maps-email-scraper`, Actor ID `4MTxdHfGoKTLDoTrD`). It lets Claude Desktop, Claude Code, Cursor, VS Code, Windsurf, Codex CLI, and OpenAI agents find Google Maps businesses and extract published website emails, international phone numbers, and social profiles with no browser, no Google login, and no Google Maps API key.

For workflow automation outside MCP, see the companion [n8n workflows and Make.com blueprints repository](https://github.com/benthepythondev00/apify-google-maps-email-scraper-n8n-make-templates).

## Quick Start: Connect in 30 Seconds

### Option A: Hosted Apify MCP (No Local Install)

Connect directly to Apify's Streamable HTTP MCP endpoint:

```text
https://mcp.apify.com/?actors=benthepythondev/google-maps-email-scraper
```

Claude Code CLI:

```bash
claude mcp add --transport http apify-google-maps-emails \
  "https://mcp.apify.com/?actors=benthepythondev/google-maps-email-scraper" \
  --header "Authorization: Bearer YOUR_APIFY_TOKEN"
```

### Option B: Local MIT Stdio Server (Node.js or Python, Zero Dependencies)

```bash
git clone https://github.com/benthepythondev00/apify-google-maps-email-scraper-mcp.git
cd apify-google-maps-email-scraper-mcp
export APIFY_TOKEN="your_apify_api_token"
node --test tests/test_wrapper.mjs
python3 -m unittest discover -s tests -p "test_*.py" -v
```

Get your Apify API token at [console.apify.com/settings/integrations](https://console.apify.com/settings/integrations).

## Which MCP Tools Are Included?

All four tools are marked read-only (`readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`) and call the Apify Actor synchronously via `POST https://api.apify.com/v2/acts/benthepythondev~google-maps-email-scraper/run-sync-get-dataset-items`.

| Tool | Purpose | Key Inputs |
|---|---|---|
| `search_google_maps_emails` | Search Google Maps by niche and city (or multi-query / multi-location) and crawl each place's website (home, contact, imprint, about) for published emails, phones, and social links | `query`, `location`, `queries`, `locations`, `maxResults`, `requireEmail`, `skipClosed`, `minRating`, `minReviews`, `language`, `countryCode`, `onlyNew`, `monitorId`, `excludePlaceIds`, `maxTotalChargeUsd` |
| `enrich_places_contacts` | Enrich known Google Maps place links, `ChIJ...` place IDs, or `0x...:0x...` feature IDs in `place_urls` mode with website emails, phones, and social links | `placeUrls`, `requireEmail`, `skipClosed`, `language`, `countryCode`, `maxTotalChargeUsd` |
| `extract_website_contacts` | Crawl business websites or domains directly in `websites` mode without calling Google Maps to return published emails, source pages, confidence scores, phones, and social profiles | `websites`, `requireEmail`, `maxTotalChargeUsd` |
| `summarize_email_outreach_list` | Run a city/niche search and compute outreach readiness metrics: email coverage %, average `email_confidence`, `email_source` breakdown, phone coverage %, social network counts, and top 5 outreach-ready leads | Same search inputs as `search_google_maps_emails` |

## Client Setup Snippets

Ready-to-paste config files live in `configs/`:

- **Claude Desktop** (`configs/claude-desktop.json`):

```json
{
  "mcpServers": {
    "apify-google-maps-email-scraper": {
      "command": "node",
      "args": ["/ABSOLUTE/PATH/TO/apify-google-maps-email-scraper-mcp/src/server.mjs"],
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

To run the Python stdio server instead of Node.js, swap `"command": "python3"` and `"args": ["/ABSOLUTE/PATH/TO/apify-google-maps-email-scraper-mcp/python/google_maps_email_apify_mcp.py"]`.

## How Much Does Each Run Cost on Apify?

Live Pay-per-Event pricing verified from the Apify API on 2026-12-25 (in effect since 2026-10-19):

| Apify Plan | Price per Place with Contacts | Price per 1,000 Places | Actor Start Event (per GB) |
|---|---|---|---|
| Free | $0.0030 | $3.00 | $0.0000500 |
| Bronze | $0.0028 | $2.80 | $0.0000475 |
| Silver | $0.0026 | $2.60 | $0.0000450 |
| Gold | $0.0024 | $2.40 | $0.0000425 |
| Platinum | $0.0024 | $2.40 | $0.0000425 |
| Diamond | $0.0024 | $2.40 | $0.0000425 |

- **One price per saved row:** emails, website phone numbers, and 7 social networks (Facebook, Instagram, LinkedIn, X, YouTube, TikTok, Xing) cost $0 extra.
- **Not charged:** places without an email when `requireEmail: true` is set, places dropped by `minRating`, `minReviews`, `skipClosed`, or `excludePlaceIds`, places outside the OpenStreetMap city boundary, and places already saved in `onlyNew` monitor mode.
- **Spend cap:** pass `maxTotalChargeUsd` (for example `0.25`) on any tool call to cap run spend.

## Live Sample Output

Verified output captured from live Apify run `LiKg7ulK2zrtnUFF8` (dataset `R5pUkcYuoUbaGNPqS`, build `1.0.31`, 2026-12-18, query `"dentist"` in `"Austin, TX"`, 48 fields per row). See all 3 full rows in [`examples/live-sample-leads.json`](examples/live-sample-leads.json).

```json
{
  "name": "ATX Family Dental",
  "website": "https://www.atxfamilydental.com/",
  "domain": "atxfamilydental.com",
  "phone": "+15127173147",
  "address": "707 W 34th St # 103, Austin, TX 78705",
  "rating": 4.9,
  "review_count": 943,
  "primary_email": "info@atxfamilydental.com",
  "email_confidence": 90,
  "email_source": "website",
  "has_email": true,
  "has_phone": true,
  "socials": {
    "instagram": "https://www.instagram.com/atxfamilydental/"
  },
  "place_id": "ChIJb5gBC-u0RIYRHkntaUcdJGs",
  "lead_score": 100
}
```

## Limits and Data Use

- **Published emails only:** Google Maps listings do not include email addresses. The Actor crawls up to 10 pages per business website (home, contact, imprint, about) and extracts only published emails without guessing `info@` addresses. In Apify benchmarks, 45 of 100 dentists in Austin, TX and 40 of 44 dentists in Leipzig, Germany published an email on their websites. Set `requireEmail: true` to save and pay only for places with an email.
- **Confidence score, no SMTP probe:** `email_confidence` scores how the address was found (95 on own-domain imprint, 90 elsewhere on own domain, 75 on another domain with valid MX, 55 otherwise). `email_verified` is always `null` because the Actor does not send test emails.
- **City boundaries:** Boundaries come from OpenStreetMap (simplified to ~100 m) and tile past Google's ~200-place single list.
- **Lawful use:** Business contact details of sole traders or named employees may constitute personal data under GDPR, CCPA, CAN-SPAM, and local outreach laws. Verify your lawful basis before storing or contacting leads.

## Official Registry and Discovery Metadata

- **Official MCP Registry:** `io.github.benthepythondev00/google-maps-email-scraper` (`server.json`)
- **Glama:** `glama.json`
- **Structured Data:** `schema.jsonld` (`SoftwareSourceCode` + `SoftwareApplication` JSON-LD)
- **LLM Index:** `llms.txt` (optional developer index for non-Google AI clients; ignored by Google Search)
- **Prompt Examples:** `prompts.md`

## License

MIT License. See [`LICENSE`](LICENSE).
