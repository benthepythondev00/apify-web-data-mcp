# Subito Scraper MCP Wrapper Kit for Apify

**Subito Scraper MCP Wrapper Kit** is an MIT-licensed, zero-dependency Node.js (`>= 18`) and Python (`>= 3.10`) Model Context Protocol (MCP) stdio server for [Subito Scraper - Italian Classifieds Data](https://apify.com/benthepythondev/subito-scraper) on Apify (`benthepythondev/subito-scraper`, Actor ID `GcGjxVfJvjYcjv8D0`). It gives Claude Desktop, Claude Code, Cursor, VS Code Copilot, Windsurf, Codex CLI, and OpenAI Agents direct read-only access to live Subito.it Italian classifieds (real estate, cars, electronics, and wanted ads) with 18 structured fields per listing.

- **Apify Actor:** [https://apify.com/benthepythondev/subito-scraper](https://apify.com/benthepythondev/subito-scraper)
- **Hosted Apify MCP (Streamable HTTP):** `https://mcp.apify.com/?actors=benthepythondev/subito-scraper` (exposes `benthepythondev--subito-scraper`)
- **Official MCP Registry ID:** `io.github.benthepythondev00/subito-scraper`
- **Workflow templates (n8n & Make.com):** [apify-subito-scraper-n8n-make-templates](https://github.com/benthepythondev00/apify-subito-scraper-n8n-make-templates)
- **Maintainer:** `benthepythondev00` | **License:** MIT | **Last verified:** 2026-12-25 (live Apify run `sj5lKoEC644rTKKar`)

## What does this MCP wrapper kit include?

- **Zero-dependency Node.js stdio server** (`src/server.mjs`, Node.js 18+) using native `fetch` and JSON-RPC 2.0.
- **Zero-dependency Python stdio server** (`python/subito_apify_mcp.py`, Python 3.10+) using only the standard library.
- **4 read-only MCP tools** with `readOnlyHint: true` and `destructiveHint: false` plus optional `maxTotalChargeUsd` spend caps.
- **8 copy-paste client configs** in `configs/` (Claude Desktop, Claude Code, Cursor, VS Code, Windsurf, Codex CLI, ChatGPT Responses API, OpenAI Agents SDK).
- **Verified live sample output** in `examples/live-sample-listings.json` captured from Apify run `sj5lKoEC644rTKKar` (2026-12-22).
- **Registry and discovery files:** `server.json`, `glama.json`, `schema.jsonld`, `llms.txt`, and `prompts.md`.

## Quick start (Hosted Apify MCP or Local stdio)

### Option 1: Hosted Apify MCP (zero local install)

Connect any MCP client that supports Streamable HTTP directly to:

```text
https://mcp.apify.com/?actors=benthepythondev/subito-scraper
```

Authenticate with Apify OAuth on first connect or pass `Authorization: Bearer <YOUR_APIFY_TOKEN>`.

For Claude Code:

```bash
claude mcp add --transport http apify-subito-scraper \
  "https://mcp.apify.com/?actors=benthepythondev/subito-scraper" \
  --header "Authorization: Bearer $APIFY_TOKEN"
```

### Option 2: Local MIT stdio server (Node.js or Python)

```bash
git clone https://github.com/benthepythondev00/apify-subito-scraper-mcp.git
cd apify-subito-scraper-mcp
npm test
```

Run with Node.js:

```bash
APIFY_TOKEN=YOUR_APIFY_TOKEN node src/server.mjs
```

Or run with Python:

```bash
APIFY_TOKEN=YOUR_APIFY_TOKEN python3 python/subito_apify_mcp.py
```

### Claude Desktop / Cursor / Windsurf config

```json
{
  "mcpServers": {
    "apify-subito-scraper": {
      "command": "node",
      "args": ["/ABSOLUTE/PATH/TO/apify-subito-scraper-mcp/src/server.mjs"],
      "env": {
        "APIFY_TOKEN": "YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

See `configs/` for ready-to-paste snippets for `claude-code.md`, `vscode.mcp.json`, `codex-cli.toml`, `chatgpt-responses-api.json`, and `openai-agents-sdk.py`.

## Available MCP tools

| Tool | Purpose | Key arguments |
|------|---------|---------------|
| `search_subito_listings` | Search Subito.it classifieds by keyword and return all 18 structured fields. | `query`, `type` (`"s"` or `"k"`), `maxResults` (`1..1000`), `useApifyProxy`, `maxTotalChargeUsd` |
| `search_subito_wanted_ads` | Search Subito.it buyer-wanted ads (`type="k"`) to track active buyer demand. | `query`, `maxResults`, `useApifyProxy`, `maxTotalChargeUsd` |
| `find_subito_seller_leads` | Filter and rank listings by agency vs private seller, phone presence, region, province, EUR price, and minimum sqm. | `query`, `sellerType` (`"all"`, `"company"`, `"private"`), `requirePhone`, `region`, `province`, `minPriceEur`, `maxPriceEur`, `minSizeSqm` |
| `summarize_subito_market` | Compute market benchmarks: listing count, company share %, phone share %, min/median/max EUR price, median EUR/sqm, region breakdown, and top advertisers. | `query`, `type`, `maxResults`, `useApifyProxy`, `maxTotalChargeUsd` |

## Live sample output (Apify run `sj5lKoEC644rTKKar`)

Captured on 2026-12-22 from `benthepythondev/subito-scraper` with `{"query": "appartamento", "type": "s", "maxResults": 10, "useApifyProxy": true}` (full 3-record sample in `examples/live-sample-listings.json`):

```json
{
  "item_id": "id:ad:613441167:list:672767113",
  "title": "APPARTAMENTO NUOVO MQ.100 ANNO 2026-A/4-222.000",
  "category": "Appartamenti",
  "price_eur": 222000,
  "price_raw": "222000 €",
  "size": "107 mq",
  "rooms": "4",
  "town": "Termoli",
  "province": "Campobasso",
  "region": "Molise",
  "advertiser_name": "Immobiliare Fiorilli",
  "advertiser_phone": null,
  "is_company": true,
  "url": "https://www.subito.it/appartamenti/appartamento-nuovo-mq-100-anno-2026-a-4-222-000-campobasso-672767113.htm",
  "date": "2026-12-22 12:58:02",
  "query": "appartamento"
}
```

## Pricing (Pay per Event on Apify)

This wrapper is MIT-licensed and free to self-host. Underlying runs are billed by Apify on the [Subito Scraper](https://apify.com/benthepythondev/subito-scraper) Pay-per-Event schedule (verified 2026-12-25):

| Apify Plan | Price per listing (`result`) | Per 1,000 listings | Actor start (per GB memory) |
|------------|-----------------------------:|-------------------:|----------------------------:|
| Free | `$0.005` | `$5.00` | `$0.00005` |
| Bronze | `$0.0045` | `$4.50` | `$0.000045` |
| Silver | `$0.00425` | `$4.25` | `$0.0000425` |
| Gold | `$0.004` | `$4.00` | `$0.00004` |
| Platinum | `$0.00375` | `$3.75` | `$0.0000375` |
| Diamond | `$0.0035` | `$3.50` | `$0.000035` |

Pass `maxTotalChargeUsd` on any tool call to cap maximum run spend.

## Frequently asked questions

### Do I need a Subito.it login or API key?

No. The Apify Actor calls Subito.it's public JSON search API over Italian residential proxies (`useApifyProxy: true`). You only need an Apify API token (`APIFY_TOKEN`) from [Apify Console Integrations](https://console.apify.com/settings/integrations).

### Does it work for cars, electronics, and non-property categories?

Yes. Any keyword works (`appartamento`, `fiat panda`, `iphone 15`, `vespa`). When `size` contains square meters (for example `107 mq`), `find_subito_seller_leads` and `summarize_subito_market` automatically compute `size_sqm` and `price_per_sqm_eur`; for non-property categories those fields return `null`.

### How do I run the offline tests?

```bash
node --test tests/test_wrapper.mjs
python3 -m unittest discover -s tests -p "test_*.py" -v
```
