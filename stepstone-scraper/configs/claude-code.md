# Claude Code setup

## Option A: Hosted Apify MCP (Streamable HTTP, no local clone)

```bash
claude mcp add --transport http stepstone-scraper \
  "https://mcp.apify.com/?actors=benthepythondev/stepstone-scraper" \
  --header "Authorization: Bearer $APIFY_TOKEN"
```

## Option B: Local MIT stdio wrapper (Node.js)

```bash
claude mcp add stepstone-scraper \
  -e APIFY_TOKEN="$APIFY_TOKEN" \
  -- node /ABSOLUTE/PATH/TO/stepstone-scraper-mcp/src/server.mjs
```

## Option C: Local MIT stdio wrapper (Python)

```bash
claude mcp add stepstone-scraper \
  -e APIFY_TOKEN="$APIFY_TOKEN" \
  -- python3 /ABSOLUTE/PATH/TO/stepstone-scraper-mcp/python/stepstone_scraper_mcp.py
```
