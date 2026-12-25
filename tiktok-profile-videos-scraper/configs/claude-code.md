# Claude Code Setup

## Local stdio server (Node.js)
```bash
claude mcp add apify-tiktok-profile-videos-scraper \
  -e APIFY_TOKEN=YOUR_APIFY_TOKEN \
  -- node "/ABSOLUTE/PATH/TO/apify-tiktok-profile-videos-scraper-mcp/src/server.mjs"
```

## Local stdio server (Python)
```bash
claude mcp add apify-tiktok-profile-videos-scraper \
  -e APIFY_TOKEN=YOUR_APIFY_TOKEN \
  -- python3 "/ABSOLUTE/PATH/TO/apify-tiktok-profile-videos-scraper-mcp/python/tiktok_profile_videos_apify_mcp.py"
```

## Hosted Apify MCP (Streamable HTTP)
```bash
claude mcp add --transport http apify-tiktok-profile-videos-hosted \
  "https://mcp.apify.com/?actors=benthepythondev/tiktok-profile-videos-scraper" \
  --header "Authorization: Bearer YOUR_APIFY_TOKEN"
```
