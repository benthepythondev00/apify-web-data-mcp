# Claude Code MCP Setup

Add the local Node.js stdio MCP server:

```bash
claude mcp add apify-craigslist-real-estate \
  -e APIFY_TOKEN=YOUR_APIFY_TOKEN \
  -- node "/ABSOLUTE/PATH/TO/apify-craigslist-real-estate-scraper-mcp/src/server.mjs"
```

Or add the Python stdio MCP server:

```bash
claude mcp add apify-craigslist-real-estate \
  -e APIFY_TOKEN=YOUR_APIFY_TOKEN \
  -- python3 "/ABSOLUTE/PATH/TO/apify-craigslist-real-estate-scraper-mcp/python/craigslist_apify_mcp.py"
```

Or connect directly to Hosted Apify MCP (Streamable HTTP, no local clone):

```bash
claude mcp add --transport http apify-craigslist-real-estate \
  "https://mcp.apify.com/?actors=benthepythondev/craigslist-real-estate-scraper" \
  --header "Authorization: Bearer YOUR_APIFY_TOKEN"
```
