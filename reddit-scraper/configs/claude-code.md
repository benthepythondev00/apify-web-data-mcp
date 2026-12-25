# Claude Code Setup

## Option A: Local MIT stdio server (Node.js >= 18)

```bash
claude mcp add apify-reddit-scraper \
  -e APIFY_TOKEN=YOUR_APIFY_TOKEN \
  -- node "/ABSOLUTE/PATH/TO/apify-reddit-scraper-mcp/src/server.mjs"
```

## Option B: Local MIT stdio server (Python >= 3.10)

```bash
claude mcp add apify-reddit-scraper \
  -e APIFY_TOKEN=YOUR_APIFY_TOKEN \
  -- python3 "/ABSOLUTE/PATH/TO/apify-reddit-scraper-mcp/python/reddit_scraper_apify_mcp.py"
```

## Option C: Hosted Apify MCP (Streamable HTTP, no clone required)

```bash
claude mcp add --transport http apify-reddit-scraper \
  "https://mcp.apify.com/?actors=benthepythondev/reddit-scraper" \
  --header "Authorization: Bearer YOUR_APIFY_TOKEN"
```
