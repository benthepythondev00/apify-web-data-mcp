# Claude Code MCP Setup

Add the local Node.js stdio server:

```bash
claude mcp add apify-google-maps-business-scraper \
  -e APIFY_TOKEN=YOUR_APIFY_TOKEN \
  -- node "/ABSOLUTE/PATH/TO/apify-google-maps-business-scraper-mcp/src/server.mjs"
```

Or add the local Python stdio server:

```bash
claude mcp add apify-google-maps-business-scraper \
  -e APIFY_TOKEN=YOUR_APIFY_TOKEN \
  -- python3 "/ABSOLUTE/PATH/TO/apify-google-maps-business-scraper-mcp/python/google_maps_business_apify_mcp.py"
```

Or connect directly to Hosted Apify MCP without cloning:

```bash
claude mcp add --transport http apify-google-maps-leads \
  "https://mcp.apify.com/?actors=benthepythondev/google-maps-business-scraper" \
  --header "Authorization: Bearer YOUR_APIFY_TOKEN"
```
