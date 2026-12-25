# Claude Code MCP Setup

Add the local Node.js stdio server:

```bash
claude mcp add apify-bestbuy-scraper \
  -e APIFY_TOKEN=YOUR_APIFY_TOKEN \
  -- node "/ABSOLUTE/PATH/TO/apify-bestbuy-scraper-mcp/src/server.mjs"
```

Or add the local Python stdio server:

```bash
claude mcp add apify-bestbuy-scraper \
  -e APIFY_TOKEN=YOUR_APIFY_TOKEN \
  -- python3 "/ABSOLUTE/PATH/TO/apify-bestbuy-scraper-mcp/python/bestbuy_apify_mcp.py"
```

Or connect directly to Hosted Apify MCP without cloning:

```bash
claude mcp add --transport http apify-bestbuy-scraper \
  "https://mcp.apify.com/?actors=benthepythondev/bestbuy-scraper" \
  --header "Authorization: Bearer YOUR_APIFY_TOKEN"
```
