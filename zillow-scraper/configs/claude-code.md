# Claude Code MCP Setup

Add the local Node.js stdio server:

```bash
claude mcp add apify-zillow-scraper \
  -e APIFY_TOKEN=YOUR_APIFY_TOKEN \
  -- node "/ABSOLUTE/PATH/TO/apify-zillow-scraper-mcp/src/server.mjs"
```

Or connect directly to Hosted Apify MCP without a local clone:

```bash
claude mcp add --transport http apify-zillow-hosted \
  "https://mcp.apify.com/?actors=benthepythondev/zillow-scraper" \
  --header "Authorization: Bearer YOUR_APIFY_TOKEN"
```
