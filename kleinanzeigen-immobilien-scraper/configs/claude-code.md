# Claude Code setup for Kleinanzeigen Immobilien Scraper MCP

## Option A: Hosted Apify MCP (Streamable HTTP)

```bash
claude mcp add --transport http kleinanzeigen-immobilien-scraper \
  "https://mcp.apify.com/?actors=benthepythondev/kleinanzeigen-immobilien-scraper" \
  --header "Authorization: Bearer $APIFY_TOKEN"
```

## Option B: Local MIT stdio server (Node.js)

```bash
claude mcp add kleinanzeigen-immobilien-scraper \
  -e APIFY_TOKEN=$APIFY_TOKEN \
  -- node /ABSOLUTE/PATH/TO/kleinanzeigen-immobilien-scraper-mcp/src/server.mjs
```
