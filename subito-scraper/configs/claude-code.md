# Claude Code setup

## Option A: Local MIT stdio server (Node.js)

```bash
claude mcp add apify-subito-scraper \
  -e APIFY_TOKEN=YOUR_APIFY_TOKEN \
  -- node "/ABSOLUTE/PATH/TO/apify-subito-scraper-mcp/src/server.mjs"
```

## Option B: Hosted Apify MCP (Streamable HTTP, no local clone)

```bash
claude mcp add --transport http apify-subito-scraper \
  "https://mcp.apify.com/?actors=benthepythondev/subito-scraper" \
  --header "Authorization: Bearer $APIFY_TOKEN"
```
