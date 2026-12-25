# Claude Code setup for Kleinanzeigen Jobs Scraper MCP

## Option A: Hosted Apify MCP (Streamable HTTP)

```bash
claude mcp add --transport http kleinanzeigen-jobs-scraper \
  "https://mcp.apify.com/?actors=benthepythondev/kleinanzeigen-jobs-scraper" \
  --header "Authorization: Bearer $APIFY_TOKEN"
```

## Option B: Local MIT stdio server (Node.js)

```bash
claude mcp add kleinanzeigen-jobs-scraper \
  -e APIFY_TOKEN=$APIFY_TOKEN \
  -- node /ABSOLUTE/PATH/TO/kleinanzeigen-jobs-scraper-mcp/src/server.mjs
```
