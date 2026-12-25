# Add Instagram Video Downloader MCP to Claude Code

## Local stdio server (Node.js >= 18)

```bash
claude mcp add apify-instagram-video-downloader \
  -e APIFY_TOKEN=YOUR_APIFY_TOKEN \
  -- node "/ABSOLUTE/PATH/TO/apify-instagram-video-downloader-mcp/src/server.mjs"
```

## Local stdio server (Python >= 3.10)

```bash
claude mcp add apify-instagram-video-downloader \
  -e APIFY_TOKEN=YOUR_APIFY_TOKEN \
  -- python3 "/ABSOLUTE/PATH/TO/apify-instagram-video-downloader-mcp/python/instagram_video_downloader_apify_mcp.py"
```

## Hosted Apify MCP (Streamable HTTP, no local clone)

```bash
claude mcp add --transport http apify-instagram-video-downloader \
  "https://mcp.apify.com/?actors=benthepythondev/instagram-video-downloader" \
  --header "Authorization: Bearer YOUR_APIFY_TOKEN"
```
