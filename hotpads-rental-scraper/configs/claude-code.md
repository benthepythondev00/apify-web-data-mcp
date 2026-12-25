# Claude Code setup

## Option A: Local zero-dependency Node.js stdio server

```bash
claude mcp add apify-hotpads-scraper \
  -e APIFY_TOKEN=YOUR_APIFY_TOKEN \
  -- node "/ABSOLUTE/PATH/TO/apify-hotpads-scraper-mcp/src/server.mjs"
```

## Option B: Local zero-dependency Python stdio server

```bash
claude mcp add apify-hotpads-scraper \
  -e APIFY_TOKEN=YOUR_APIFY_TOKEN \
  -- python3 "/ABSOLUTE/PATH/TO/apify-hotpads-scraper-mcp/python/hotpads_apify_mcp.py"
```

## Option C: Hosted Apify MCP (Streamable HTTP, no local clone)

```bash
claude mcp add --transport http apify-hotpads-hosted \
  "https://mcp.apify.com/?actors=benthepythondev/hotpads-rental-scraper" \
  --header "Authorization: Bearer YOUR_APIFY_TOKEN"
```
