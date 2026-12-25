# Claude Code setup

## Option A: Local zero-dependency Node.js stdio server

```bash
claude mcp add apify-zumper-rental-scraper \
  -e APIFY_TOKEN=YOUR_APIFY_TOKEN \
  -- node "/ABSOLUTE/PATH/TO/apify-zumper-rental-scraper-mcp/src/server.mjs"
```

## Option B: Local zero-dependency Python stdio server

```bash
claude mcp add apify-zumper-rental-scraper \
  -e APIFY_TOKEN=YOUR_APIFY_TOKEN \
  -- python3 "/ABSOLUTE/PATH/TO/apify-zumper-rental-scraper-mcp/python/zumper_apify_mcp.py"
```

## Option C: Hosted Apify MCP (Streamable HTTP, no local clone)

```bash
claude mcp add --transport http apify-zumper-hosted \
  "https://mcp.apify.com/?actors=benthepythondev/zumper-rental-scraper" \
  --header "Authorization: Bearer YOUR_APIFY_TOKEN"
```
