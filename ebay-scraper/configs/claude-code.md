# Claude Code Setup

## Option A: Hosted Apify MCP (Streamable HTTP)
```bash
claude mcp add --transport http apify-ebay-scraper \
  "https://mcp.apify.com/?actors=benthepythondev/ebay-scraper" \
  --header "Authorization: Bearer $APIFY_TOKEN"
```

## Option B: Local MIT stdio wrapper (Node.js)
```bash
claude mcp add apify-ebay-scraper \
  -e APIFY_TOKEN="$APIFY_TOKEN" \
  -- node /ABSOLUTE/PATH/TO/apify-ebay-scraper-mcp/src/server.mjs
```

## Option C: Local MIT stdio wrapper (Python)
```bash
claude mcp add apify-ebay-scraper \
  -e APIFY_TOKEN="$APIFY_TOKEN" \
  -- python3 /ABSOLUTE/PATH/TO/apify-ebay-scraper-mcp/python/ebay_apify_mcp.py
```
