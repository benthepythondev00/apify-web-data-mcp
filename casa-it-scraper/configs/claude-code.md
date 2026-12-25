# Claude Code setup

## Option A: Local MIT stdio server (Node.js)

```bash
claude mcp add apify-casa-it-scraper \
  -e APIFY_TOKEN=YOUR_APIFY_TOKEN \
  -- node "/ABSOLUTE/PATH/TO/apify-casa-it-scraper-mcp/src/server.mjs"
```

## Option B: Hosted Apify MCP (Streamable HTTP, no local clone)

```bash
claude mcp add --transport http apify-casa-it-scraper \
  "https://mcp.apify.com/?actors=benthepythondev/casa-it-scraper" \
  --header "Authorization: Bearer $APIFY_TOKEN"
```
