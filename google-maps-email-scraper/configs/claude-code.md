# Claude Code MCP Setup

Add the local Node.js stdio server:

```bash
claude mcp add apify-google-maps-email-scraper \
  -e APIFY_TOKEN=YOUR_APIFY_TOKEN \
  -- node "/ABSOLUTE/PATH/TO/apify-google-maps-email-scraper-mcp/src/server.mjs"
```

Or add the local Python stdio server:

```bash
claude mcp add apify-google-maps-email-scraper \
  -e APIFY_TOKEN=YOUR_APIFY_TOKEN \
  -- python3 "/ABSOLUTE/PATH/TO/apify-google-maps-email-scraper-mcp/python/google_maps_email_apify_mcp.py"
```

Or connect directly to Hosted Apify MCP without cloning:

```bash
claude mcp add --transport http apify-google-maps-emails \
  "https://mcp.apify.com/?actors=benthepythondev/google-maps-email-scraper" \
  --header "Authorization: Bearer YOUR_APIFY_TOKEN"
```
