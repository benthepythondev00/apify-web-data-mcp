# Add Instagram Reel Transcript Scraper MCP to Claude Code

## Local stdio server (Node.js >= 18)

```bash
claude mcp add apify-instagram-reel-transcript-scraper \
  -e APIFY_TOKEN=YOUR_APIFY_TOKEN \
  -- node "/ABSOLUTE/PATH/TO/apify-instagram-reel-transcript-scraper-mcp/src/server.mjs"
```

## Local stdio server (Python >= 3.10)

```bash
claude mcp add apify-instagram-reel-transcript-scraper \
  -e APIFY_TOKEN=YOUR_APIFY_TOKEN \
  -- python3 "/ABSOLUTE/PATH/TO/apify-instagram-reel-transcript-scraper-mcp/python/instagram_reel_transcript_scraper_apify_mcp.py"
```

## Hosted Apify MCP (Streamable HTTP, no local clone)

```bash
claude mcp add --transport http apify-instagram-reel-transcript-scraper \
  "https://mcp.apify.com/?actors=benthepythondev/instagram-reel-transcript-scraper" \
  --header "Authorization: Bearer YOUR_APIFY_TOKEN"
```
