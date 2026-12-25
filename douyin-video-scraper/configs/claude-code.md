# Claude Code Setup

## Option A: Local stdio server (Node.js)

```bash
claude mcp add apify-douyin-video-scraper \
  -e APIFY_TOKEN=YOUR_APIFY_TOKEN \
  -- node "/ABSOLUTE/PATH/TO/apify-douyin-video-scraper-mcp/src/server.mjs"
```

## Option B: Local stdio server (Python)

```bash
claude mcp add apify-douyin-video-scraper \
  -e APIFY_TOKEN=YOUR_APIFY_TOKEN \
  -- python3 "/ABSOLUTE/PATH/TO/apify-douyin-video-scraper-mcp/python/douyin_video_scraper_apify_mcp.py"
```

## Option C: Hosted Apify MCP (Streamable HTTP)

```bash
claude mcp add --transport http apify-douyin-video-scraper \
  "https://mcp.apify.com/?actors=benthepythondev/douyin-video-scraper" \
  --header "Authorization: Bearer YOUR_APIFY_TOKEN"
```
