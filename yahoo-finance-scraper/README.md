# Yahoo Finance Scraper MCP Wrapper Kit for Apify (MIT)

Yahoo Finance Scraper MCP is an open-source, MIT-licensed Model Context Protocol (MCP) stdio wrapper and hosted MCP configuration kit for the [Yahoo Finance Scraper: yfinance Alternative, Quotes](https://apify.com/benthepythondev/yahoo-finance-scraper) Actor on Apify. It connects Claude Desktop, Claude Code, Cursor, VS Code, Windsurf, Codex CLI, and OpenAI Agents SDK to live stock quotes, 43 valuation and company profile fields, OHLCV history, financial statements, holders, analyst targets, earnings, dividends, splits, and news without crumb-token errors, `429 Too Many Requests` IP blocks, or a Yahoo account.

- **Runtimes:** Zero-dependency Node.js (`>= 18`, `src/server.mjs`) and Python (`>= 3.10`, `python/yahoo_finance_apify_mcp.py`)
- **Apify Actor:** [benthepythondev/yahoo-finance-scraper](https://apify.com/benthepythondev/yahoo-finance-scraper) (Actor ID `a5VFe88jLw3tn4G2C`, 1,044 total users, 75 users in the last 30 days, 21,219 total runs)
- **Hosted Apify MCP:** `https://mcp.apify.com/?actors=benthepythondev/yahoo-finance-scraper` (tool `benthepythondev--yahoo-finance-scraper`)
- **REST Endpoint:** `POST https://api.apify.com/v2/acts/benthepythondev~yahoo-finance-scraper/run-sync-get-dataset-items?clean=true&format=json`
- **Companion templates:** [n8n and Make.com workflow templates](https://github.com/benthepythondev00/apify-yahoo-finance-scraper-n8n-make-templates)
- **License:** MIT (`LICENSE`)
- **Author:** [benthepythondev00](https://github.com/benthepythondev00)
- **Last verified:** 2026-12-25 (live Apify run `uQscxDdoiVaOudIV0`, dataset `C1F4FXOVpiNZMD5vC`, AAPL and MSFT records)

## How does this compare to self-hosted yfinance and licensed feeds?

Checked against live store and vendor documentation as of 2026-12-25:

| Requirement | Self-hosted `yfinance` | Yahoo Finance Scraper on Apify | Licensed feeds (for example FMP) |
|---|---|---|---|
| Crumb tokens, cookies, and HTTP 429s | Breaks periodically (`YFRateLimitError`, IP rate limits) | Handled inside the Apify Actor runtime; authenticate only with `APIFY_TOKEN` | Not applicable (official licensed API) |
| Multi-block billing (quote + info + 1y OHLCV + financials + news) | Free, but you host and maintain it | 1 record and 1 charge per ticker ($0.00375 Free, $0.003 Gold+) | Subscription tiers with per-endpoint call limits |
| Batch size per call | Manual threading/rate limiting | Up to 50 tickers per run with optional `maxTotalChargeUsd` spend cap | Varies by plan |
| AI agent integration (MCP) | Build and host your own wrapper | Hosted Apify MCP + zero-dependency MIT Node.js and Python stdio servers | Custom API client required |

Honest trade-off: for a large quote-only scan of thousands of symbols, a per-row quote scraper or a bulk licensed market-data feed can be cheaper per symbol. This Actor wins when each ticker needs combined quotes, fundamentals, OHLCV history, financial statements, recommendations, or news in one record. This repository is an independent open-source wrapper and is not affiliated with, endorsed by, or sponsored by Yahoo or Yahoo Finance.

## What tools does this MCP server provide?

All four tools are read-only (`readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: true`).

| Tool | Purpose | Key arguments |
|---|---|---|
| `get_yahoo_finance_data` | Fetch any subset of all 10 data blocks (`quote`, `info`, `history`, `financials`, `holders`, `recommendations`, `earnings`, `dividends`, `splits`, `news`) for up to 50 tickers | `tickers`, `dataTypes`, `historyPeriod`, `historyInterval`, `maxTotalChargeUsd` |
| `get_stock_quotes` | Return a flattened quote and valuation snapshot (`price`, `previous_close`, `change_pct`, `market_cap`, `pe_ratio`, `forward_pe`, `target_mean_price`, `upside_pct`, `recommendation`) | `tickers`, `includeInfo`, `maxTotalChargeUsd` |
| `get_stock_financials_and_history` | Bundle `quote`, `info`, `history`, `financials`, and optional `earnings`/`dividends`/`splits` into one per-ticker record (1 charge per ticker) | `tickers`, `historyPeriod`, `historyInterval`, `includeEarnings`, `includeDividendsAndSplits`, `maxTotalChargeUsd` |
| `screen_watchlist_valuation` | Fetch `quote`, `info`, `recommendations`, and `news`, compute implied analyst upside %, filter by `maxPeRatio`/`minMarketCap`/`recommendationFilter`, and sort by `upside_pct`, `pe_ratio`, `market_cap`, or `price` | `tickers`, `maxPeRatio`, `minMarketCap`, `recommendationFilter`, `sortBy`, `maxTotalChargeUsd` |

## Quick start (2 minutes)

1. Get your Apify API token from [Apify Console Integrations](https://console.apify.com/settings/integrations) and review the Actor on [Apify Store](https://apify.com/benthepythondev/yahoo-finance-scraper).
2. Clone this repository (no `npm install` or `pip install` needed):

```bash
git clone https://github.com/benthepythondev00/apify-yahoo-finance-scraper-mcp.git
cd apify-yahoo-finance-scraper-mcp
```

3. Run the offline test suite to verify both runtimes:

```bash
node --test tests/test_wrapper.mjs
python3 -m unittest discover -s tests -p "test_*.py" -v
```

4. Add the server to your MCP client using the copy-paste configs below, or connect directly to Hosted Apify MCP without cloning.

## Copy-paste MCP client configs

Ready-to-use config files live in `configs/`.

### Hosted Apify MCP (Streamable HTTP, no local clone)

```json
{
  "mcpServers": {
    "apify-yahoo-finance": {
      "url": "https://mcp.apify.com/?actors=benthepythondev/yahoo-finance-scraper",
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
    "apify-yahoo-finance-scraper": {
      "command": "node",
      "args": ["/ABSOLUTE/PATH/TO/apify-yahoo-finance-scraper-mcp/src/server.mjs"],
      "env": {
        "APIFY_TOKEN": "YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

### Claude Code (`configs/claude-code.md`)

```bash
claude mcp add apify-yahoo-finance-scraper \
  -e APIFY_TOKEN=YOUR_APIFY_TOKEN \
  -- node "/ABSOLUTE/PATH/TO/apify-yahoo-finance-scraper-mcp/src/server.mjs"
```

### Cursor (`configs/cursor.mcp.json`) and Windsurf (`configs/windsurf.mcp.json`)

```json
{
  "mcpServers": {
    "apify-yahoo-finance-scraper": {
      "command": "node",
      "args": ["/ABSOLUTE/PATH/TO/apify-yahoo-finance-scraper-mcp/src/server.mjs"],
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
[mcp_servers.apify-yahoo-finance-scraper]
command = "node"
args = ["/ABSOLUTE/PATH/TO/apify-yahoo-finance-scraper-mcp/src/server.mjs"]

[mcp_servers.apify-yahoo-finance-scraper.env]
APIFY_TOKEN = "YOUR_APIFY_TOKEN"
```

### OpenAI Responses API (`configs/chatgpt-responses-api.json`) and Agents SDK (`configs/openai-agents-sdk.py`)

Both files are included in `configs/` for direct Hosted Apify MCP or local stdio integration.

## Live sample output (verified 2026-12-25)

The full 2-ticker live dataset from Apify run `uQscxDdoiVaOudIV0` (dataset `C1F4FXOVpiNZMD5vC`) is committed in `examples/live-sample-tickers.json`. Excerpt for `AAPL`:

```json
{
  "symbol": "AAPL",
  "scraped_at": "2026-12-25T04:55:42.024406",
  "quote": {
    "price": 345.6700134277344,
    "previous_close": 342.59,
    "volume": 12929900,
    "market_cap": 5023339547074.279,
    "year_high": 360.8299865722656,
    "year_low": 243.4199981689453
  },
  "info": {
    "name": "Apple Inc.",
    "sector": "Technology",
    "pe_ratio": 38.49332,
    "forward_pe": 32.16,
    "target_mean_price": 350.33212,
    "recommendation": "buy"
  }
}
```

## Apify pay-per-event pricing

Verified from [Yahoo Finance Scraper on Apify](https://apify.com/benthepythondev/yahoo-finance-scraper) on 2026-12-25. One ticker is one record and one charge, regardless of how many of the 10 data blocks you request. Unknown or delisted tickers write no record and are not charged.

| Apify Plan | Per Ticker Record (`apify-default-dataset-item`) | Per 1,000 Tickers | Actor Start (`apify-actor-start`, per GB) |
|---|---|---|---|
| Free | $0.00375 | $3.75 | $0.005 |
| Bronze | $0.003375 | $3.375 | $0.0045 |
| Silver | $0.0031875 | $3.1875 | $0.00425 |
| Gold and up | $0.003 | $3.00 | $0.004 |

## Frequently asked questions

### Does this MCP server need a Yahoo account or API key?
No. Authentication uses only your Apify API token (`APIFY_TOKEN`).

### Can I cap spend per MCP tool call?
Yes. Pass `maxTotalChargeUsd` (between `0.01` and `100`) on any tool call to forward an Apify run spend cap directly in the sync API query string.

### Are n8n and Make.com workflow templates available?
Yes. See the companion MIT repository [benthepythondev00/apify-yahoo-finance-scraper-n8n-make-templates](https://github.com/benthepythondev00/apify-yahoo-finance-scraper-n8n-make-templates) for 3 importable n8n workflows, 3 Make.com blueprints, and cURL/Node/Python quickstarts.
