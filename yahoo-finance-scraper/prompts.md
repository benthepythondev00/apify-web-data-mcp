# Prompt Recipes for Yahoo Finance Scraper MCP

Copy and paste these prompts into Claude Desktop, Claude Code, Cursor, Windsurf, VS Code, or Codex CLI after connecting the MCP server.

## 1. Watchlist quote and valuation snapshot

```text
Use get_stock_quotes for AAPL, MSFT, GOOGL, AMZN, and NVDA. Show a markdown table with symbol, name, price, daily change %, market cap, trailing P/E, forward P/E, mean analyst target price, and implied upside %.
```

## 2. Full fundamentals and 1-year OHLCV history in one charge per ticker

```text
Call get_stock_financials_and_history for AAPL and MSFT with historyPeriod "1y" and historyInterval "1d". Summarize 1-year price range, revenue, net income, free cash flow, operating margin, and upcoming earnings estimates.
```

## 3. Screen a watchlist by valuation and analyst consensus

```text
Run screen_watchlist_valuation for AAPL, MSFT, GOOGL, META, NVDA, and AMD with maxPeRatio 45 and sortBy "upside_pct". Rank the matching tickers by implied analyst target upside and list the top 3 recent headlines for each.
```

## 4. Custom multi-block research pull

```text
Use get_yahoo_finance_data for tickers ["AAPL", "MSFT"] with dataTypes ["quote", "info", "recommendations", "dividends", "news"] and maxTotalChargeUsd 0.10. Compare dividend yield, analyst strongBuy/buy counts, and the 5 newest headlines.
```
