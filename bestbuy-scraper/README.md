# Best Buy Scraper + Price Change Monitor MCP Wrapper Kit for Apify

**Best Buy Scraper MCP** is an open-source, MIT-licensed, zero-dependency Node.js and Python Model Context Protocol (MCP) stdio wrapper for [Best Buy Scraper + Price Change Monitor: Deals & Open-Box](https://apify.com/benthepythondev/bestbuy-scraper) on Apify. It gives Claude, Cursor, VS Code, Windsurf, Codex CLI, and ChatGPT structured tools to search Best Buy products, extract verified SKUs and open-box offers, and run stateful price-drop monitoring with previous-price deltas and zero charges for unchanged items.

Last verified: **2026-12-25** by [benthepythondev00](https://github.com/benthepythondev00) against live Apify Actor `benthepythondev/bestbuy-scraper` (ID `pbUZ4z2ORsyKhZshL`, build `1.0.55`).

Looking for no-code automation instead? See the companion [n8n workflows and Make.com blueprints repository](https://github.com/benthepythondev00/apify-bestbuy-scraper-n8n-make-templates).

## What does this Best Buy MCP server do?

This repository wraps the Apify synchronous dataset endpoint (`POST https://api.apify.com/v2/acts/benthepythondev~bestbuy-scraper/run-sync-get-dataset-items`) behind four read-only MCP tools using only built-in Node.js (>= 18) or Python (>= 3.10) standard libraries. Every call validates inputs locally before hitting Apify, supports an optional `maxTotalChargeUsd` spend cap, and returns structured JSON with `skuId`, `title`, `brand`, `modelNumber`, `price`, `originalPrice`, `savings`, `savingsPercent`, `onSale`, `rating`, `reviewCount`, `condition`, `openBoxCondition`, and `url`. In monitor mode (`onlyChanges: true`), the Actor remembers up to 5,000 SKUs per `monitorId` for 90 days and returns only new SKUs, price changes (with `previous_price`, `price_change_amount`, and `price_change_percent`), or sale/open-box changes.

## Option A: Hosted Apify MCP (No Local Install)

If your MCP client supports Streamable HTTP, connect directly to Apify's hosted MCP endpoint for this Actor without cloning anything:

```json
{
  "mcpServers": {
    "apify-bestbuy-scraper": {
      "url": "https://mcp.apify.com/?actors=benthepythondev/bestbuy-scraper",
      "headers": {
        "Authorization": "Bearer YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

## Option B: Local Zero-Dependency Stdio Wrapper (Node.js or Python)

Clone the repository once and point your MCP client to either `src/server.mjs` (Node.js >= 18) or `python/bestbuy_apify_mcp.py` (Python >= 3.10):

```bash
git clone https://github.com/benthepythondev00/apify-bestbuy-scraper-mcp.git
cd apify-bestbuy-scraper-mcp
npm test
python3 -m unittest discover -s tests -p "test_*.py" -v
```

### Copy-Paste Client Configs

All eight ready-to-use client configurations live in [`configs/`](configs/):

| Client | Config File | Transport |
|---|---|---|
| Claude Desktop | [`configs/claude-desktop.json`](configs/claude-desktop.json) | Local stdio (Node.js) |
| Claude Code CLI | [`configs/claude-code.md`](configs/claude-code.md) | Local stdio or Hosted HTTP |
| Cursor | [`configs/cursor.mcp.json`](configs/cursor.mcp.json) | Local stdio (Node.js) |
| VS Code (Copilot MCP) | [`configs/vscode.mcp.json`](configs/vscode.mcp.json) | Local stdio with token prompt |
| Windsurf | [`configs/windsurf.mcp.json`](configs/windsurf.mcp.json) | Local stdio (Node.js) |
| OpenAI Codex CLI | [`configs/codex-cli.toml`](configs/codex-cli.toml) | Local stdio (Node.js) |
| ChatGPT / Responses API | [`configs/chatgpt-responses-api.json`](configs/chatgpt-responses-api.json) | Hosted Apify MCP HTTP |
| OpenAI Agents SDK | [`configs/openai-agents-sdk.py`](configs/openai-agents-sdk.py) | Local stdio (Node.js) |

## Which MCP tools are included?

All four tools carry MCP read-only annotations (`readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: true`).

| Tool Name | Purpose | Key Parameters |
|---|---|---|
| `search_bestbuy_products` | Search Best Buy by keyword or browse a `.c` category URL | `searchQuery`, `categoryUrl`, `minPrice`, `maxPrice`, `brands`, `minRating`, `onSaleOnly`, `openBoxOnly`, `sortBy`, `maxProducts`, `includeSpecifications`, `maxTotalChargeUsd` |
| `get_bestbuy_product_details` | Fetch full verified SKU records for up to 50 direct product or `/openbox` URLs | `productUrls` (required), `openBoxOnly`, `maxProducts`, `maxTotalChargeUsd` |
| `monitor_bestbuy_price_changes` | Stateful price-change monitor (`onlyChanges: true`) returning only new or changed SKUs | `mode`, `searchQuery` / `categoryUrl` / `productUrls`, `monitorId`, `firstRunMode` (`emitAll` or `seedOnly`), `resetState`, `openBoxOnly`, `maxTotalChargeUsd` |
| `summarize_bestbuy_deals` | Fetch products and compute min/median/average/max prices, on-sale and open-box counts, brand mix, and top 5 biggest discounts | `searchQuery`, `categoryUrl`, `productUrls`, all filter parameters, `maxTotalChargeUsd` |

## What does live sample output look like?

The file [`examples/live-sample-products.json`](examples/live-sample-products.json) contains four verified live rows returned by `benthepythondev/bestbuy-scraper` on Apify:
- Three search rows from live run `hcZ1qI8mRksW60Uev` (2026-12-25, build `1.0.55`, dataset `erXK7wjXfQRoiV21i`).
- One stateful open-box price-drop row from live run `kTdb4s8wN7MvNjZ4W` (2026-12-21, build `1.0.50`, `monitor_id: "open-box-price-watch"`), where SKU `6668412` dropped from `$234.99` to `$217.99` (`-7.23%`, `45.5%` off original `$399.99`, condition `Fair`).

```json
{
  "skuId": "6668412",
  "title": "Lenovo - IdeaPad Slim 3i 15.6\" Full HD Laptop - Intel Processor N150 (2024)- 8GB Memory 128GB Storage - Arctic Grey",
  "brand": "Lenovo",
  "modelNumber": "83L7002FUS",
  "price": 217.99,
  "originalPrice": 399.99,
  "savings": 182,
  "savingsPercent": 45.5,
  "onSale": true,
  "rating": 4.6,
  "reviewCount": 535,
  "condition": "Fair",
  "openBoxCondition": 0,
  "change_type": "price_changed",
  "monitor_id": "open-box-price-watch",
  "previous_price": 234.99,
  "price_change_amount": -17,
  "price_change_percent": -7.23
}
```

## How much does Best Buy Scraper cost on Apify?

Pricing below was read directly from the live Apify Actor API on **2026-12-25**. This MIT wrapper adds zero markup.

| Apify Plan | Per Saved Product (`apify-default-dataset-item`) | Per 1,000 Products | Per Actor Start (`apify-actor-start`, min 1 event) |
|---|---:|---:|---:|
| Free | $0.0040 | $4.00 | $0.00005 |
| Bronze | $0.0036 | $3.60 | $0.000045 |
| Silver | $0.0034 | $3.40 | $0.0000425 |
| Gold+ | $0.0032 | $3.20 | $0.00004 |

In monitor mode (`onlyChanges: true`), unchanged SKUs stay out of the dataset and are not charged. Setting `firstRunMode: "seedOnly"` stores your baseline silently on the first run with zero result charges.

## Frequently Asked Questions

### Do I need a Best Buy API key or login?
No. `benthepythondev/bestbuy-scraper` reads Best Buy's public product endpoints directly on Apify. You only need an `APIFY_TOKEN` from [Apify Console Integrations](https://console.apify.com/settings/integrations).

### How do I cap spending per AI assistant tool call?
Pass `maxTotalChargeUsd` (for example `0.10`) in any tool call. The wrapper appends `maxTotalChargeUsd` to the Apify synchronous run URL so Apify enforces the spend ceiling automatically.

### What is outside coverage?
Local store pickup inventory and delivery date promises are not verified by this public endpoint; `availability` and `isSponsored` remain `null`.

## License

MIT License. See [LICENSE](LICENSE).
