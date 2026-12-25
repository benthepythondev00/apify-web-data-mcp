# Claude Code Setup

## Option A: Hosted Apify MCP (Streamable HTTP, no local clone)

```bash
claude mcp add --transport http apify-yahoo-finance \
  "https://mcp.apify.com/?actors=benthepythondev/yahoo-finance-scraper" \
  --header "Authorization: Bearer YOUR_APIFY_TOKEN"
```

## Option B: Local MIT stdio server (Node.js)

```bash
claude mcp add apify-yahoo-finance-scraper \
  -e APIFY_TOKEN=YOUR_APIFY_TOKEN \
  -- node "/ABSOLUTE/PATH/TO/apify-yahoo-finance-scraper-mcp/src/server.mjs"
```

## Option C: Local MIT stdio server (Python)

```bash
claude mcp add apify-yahoo-finance-scraper \
  -e APIFY_TOKEN=YOUR_APIFY_TOKEN \
  -- python3 "/ABSOLUTE/PATH/TO/apify-yahoo-finance-scraper-mcp/python/yahoo_finance_apify_mcp.py"
```
