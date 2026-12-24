# Claude Code MCP Setup

## Option 1: Local MIT stdio wrapper (Node.js)

```bash
claude mcp add instagram-highlights-scraper \
  -e APIFY_TOKEN=YOUR_APIFY_TOKEN \
  -- node "/ABSOLUTE/PATH/TO/instagram-highlights-scraper-mcp/src/server.mjs"
```

## Option 2: Local MIT stdio wrapper (Python)

```bash
claude mcp add instagram-highlights-scraper \
  -e APIFY_TOKEN=YOUR_APIFY_TOKEN \
  -- python3 "/ABSOLUTE/PATH/TO/instagram-highlights-scraper-mcp/python/instagram_highlights_mcp.py"
```

## Option 3: Hosted Apify MCP (Streamable HTTP, zero local clone)

```bash
claude mcp add --transport http instagram-highlights-scraper \
  "https://mcp.apify.com/?actors=benthepythondev/instagram-highlights-scraper" \
  --header "Authorization: Bearer YOUR_APIFY_TOKEN"
```

Verify the connection:

```bash
claude mcp list
```
