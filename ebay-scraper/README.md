# eBay Scraper MCP Server for Apify (MIT)

**What is `apify-ebay-scraper-mcp`?** It is a zero-dependency, MIT-licensed Model Context Protocol (MCP) stdio wrapper in Node.js (`>= 18`) and Python (`>= 3.10`) for [**eBay Scraper - Listings, Prices & Sellers**](https://apify.com/benthepythondev/ebay-scraper) (`benthepythondev/ebay-scraper`, Actor ID `AvUqTixXJIaZRl9Vu`) on Apify. It queries the official eBay Browse API across 8 country sites without a browser, proxy, or caller-managed eBay developer key, returning 19 structured fields per listing.

- **Maintainer:** [benthepythondev00](https://github.com/benthepythondev00)
- **Last verified:** 2026-12-25 (live Apify run `Dno4DtTgChcx2OXgG`, build `1.0.19`)
- **Apify Store Actor:** https://apify.com/benthepythondev/ebay-scraper
- **Hosted Apify MCP (Streamable HTTP):** `https://mcp.apify.com/?actors=benthepythondev/ebay-scraper`
- **Official MCP Registry:** `io.github.benthepythondev00/ebay-scraper`
- **Companion n8n & Make Templates:** https://github.com/benthepythondev00/apify-ebay-scraper-n8n-make-templates
- **License:** MIT

## Quick Start: Hosted MCP vs Local Stdio Wrapper

| Setup Mode | Best For | Requirements | Endpoint / Command |
|---|---|---|---|
| **Hosted Apify MCP** | Zero local install in Claude Code, ChatGPT Responses API, or remote clients | `APIFY_TOKEN` or Apify OAuth | `https://mcp.apify.com/?actors=benthepythondev/ebay-scraper` |
| **Local Node.js stdio** | Claude Desktop, Cursor, VS Code, Windsurf, Codex CLI, OpenAI Agents SDK | Node.js 18+, `APIFY_TOKEN` | `node src/server.mjs` |
| **Local Python stdio** | Python agent pipelines with zero `pip` dependencies | Python 3.10+, `APIFY_TOKEN` | `python3 python/ebay_apify_mcp.py` |

### 1. Clone and test locally (zero dependencies)

```bash
git clone https://github.com/benthepythondev00/apify-ebay-scraper-mcp.git
cd apify-ebay-scraper-mcp
npm test
python3 -m unittest discover -s tests -p "test_*.py" -v
```

### 2. Connect your MCP client

Copy one of the ready-to-use client configurations from `configs/`:

- **Claude Desktop:** [`configs/claude-desktop.json`](configs/claude-desktop.json)
- **Claude Code:** [`configs/claude-code.md`](configs/claude-code.md)
- **Cursor:** [`configs/cursor.mcp.json`](configs/cursor.mcp.json)
- **VS Code:** [`configs/vscode.mcp.json`](configs/vscode.mcp.json)
- **Windsurf:** [`configs/windsurf.mcp.json`](configs/windsurf.mcp.json)
- **Codex CLI:** [`configs/codex-cli.toml`](configs/codex-cli.toml)
- **ChatGPT Responses API:** [`configs/chatgpt-responses-api.json`](configs/chatgpt-responses-api.json)
- **OpenAI Agents SDK:** [`configs/openai-agents-sdk.py`](configs/openai-agents-sdk.py)

Get your `APIFY_TOKEN` at https://console.apify.com/settings/integrations.

## What MCP Tools Are Included?

Every tool is annotated read-only (`readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: true`) and supports optional `maxTotalChargeUsd` spend caps.

| Tool | Purpose | Key Parameters |
|---|---|---|
| `search_ebay_listings` | Search one or more keywords across 8 eBay marketplaces | `searchQueries`, `marketplace`, `condition`, `sort`, `maxResults`, `maxTotalChargeUsd` |
| `find_ebay_newly_listed` | Fetch newly listed items (`sort: newly_listed`) for arbitrage and alerts | `searchQueries`, `marketplace`, `condition`, `maxResults`, `maxTotalChargeUsd` |
| `filter_ebay_deals` | Filter listings by landed cost (`price + shipping_cost`), discount, and seller trust | All search fields plus `maxTotalPrice`, `minDiscountPct`, `minSellerFeedbackPct`, `minSellerFeedbackScore`, `buyingOption`, `freeShippingOnly`, `titleQuery` |
| `summarize_ebay_market` | Aggregate landed price min/median/avg/max, shipping avg, discounts, and top 5 cheapest offers | `searchQueries`, `marketplace`, `condition`, `sort`, `maxResults`, `maxTotalChargeUsd` |

See [`prompts.md`](prompts.md) for copy-paste prompts.

## Supported Marketplaces, Conditions & Sort Orders

- **Marketplaces (8):** `EBAY_US`, `EBAY_GB`, `EBAY_DE`, `EBAY_FR`, `EBAY_IT`, `EBAY_ES`, `EBAY_AU`, `EBAY_CA`
- **Conditions (3):** `all`, `new`, `used`
- **Sort orders (4):** `best_match`, `price_asc`, `price_desc`, `newly_listed`
- **Limits:** `maxResults` from `1` to `10000` per query

## Live Sample Output (Run `Dno4DtTgChcx2OXgG`, 2026-12-21)

Verified live output from `benthepythondev/ebay-scraper` (build `1.0.19`, `EBAY_US`, query `"nike air max"`, 3 items in 4.4s). Full file: [`examples/live-sample-listings.json`](examples/live-sample-listings.json).

```json
{
  "item_id": "267863726302",
  "title": "Nike Air Max 90 Premium Black Iron Grey Cool Grey IX0348-001 Men's Size New",
  "price": 103.54,
  "currency": "USD",
  "original_price": 108.99,
  "discount_percentage": "5",
  "shipping_cost": 8.99,
  "condition": "New with box",
  "seller_username": "wise_sneakers",
  "seller_feedback_pct": "100.0",
  "seller_feedback_score": 26495,
  "buying_options": ["FIXED_PRICE"],
  "category": "Athletic Shoes",
  "item_location_country": "US",
  "image": "https://i.ebayimg.com/images/g/V2kAAeSwMNRrEzM4/s-l225.jpg",
  "url": "https://www.ebay.com/itm/267863726302?_skw=nike+air+max&hash=item3e5dec18de:g:V2kAAeSwMNRrEzM4",
  "marketplace": "EBAY_US",
  "search_query": "nike air max",
  "scraped_at": "2026-12-21T09:20:37.336776+00:00"
}
```

## How Much Does eBay Scraper Cost on Apify?

`benthepythondev/ebay-scraper` uses Apify **Pay per Event** pricing (verified 2026-12-25). Empty searches return 0 items and charge no item fee.

| Apify Plan | Price per Listing | Price per 1,000 Listings | Actor Start Fee |
|---|---|---|---|
| Free | $0.003 | $3.00 | $0.00005 |
| Bronze | $0.0027 | $2.70 | $0.000045 |
| Silver | $0.00255 | $2.55 | $0.0000425 |
| Gold | $0.0024 | $2.40 | $0.00004 |
| Platinum | $0.00225 | $2.25 | $0.0000375 |
| Diamond | $0.0021 | $2.10 | $0.000035 |

## Frequently Asked Questions

### Do I need an eBay Developer API key or proxy?
No. The Apify Actor calls the official eBay Browse API server-side. You only need an Apify API token (`APIFY_TOKEN`).

### Does the MCP wrapper require npm install or pip install?
No. Both `src/server.mjs` (Node.js 18+) and `python/ebay_apify_mcp.py` (Python 3.10+) use only built-in standard libraries.

### How can I cap spend on a single tool call?
Pass `maxTotalChargeUsd` (for example `0.25`) to any tool. The wrapper forwards it to Apify's `run-sync-get-dataset-items` endpoint as a query parameter.

### Where can I get n8n workflows and Make.com blueprints for this Actor?
Import ready-made workflows from the companion MIT repository: https://github.com/benthepythondev00/apify-ebay-scraper-n8n-make-templates.
