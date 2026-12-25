# Claude Code Setup for Kijiji Scraper MCP

## Option A: Hosted Apify MCP (Streamable HTTP, no local install)

```bash
claude mcp add --transport http kijiji-scraper-apify \
  "https://mcp.apify.com/?actors=benthepythondev/kijiji-scraper" \
  --header "Authorization: Bearer $APIFY_TOKEN"
```

## Option B: Local MIT Stdio Wrapper (Node.js, 4 structured tools)

```bash
git clone https://github.com/benthepythondev00/apify-kijiji-scraper-mcp.git
claude mcp add kijiji-scraper-apify \
  -e APIFY_TOKEN="$APIFY_TOKEN" \
  -- node "$(pwd)/apify-kijiji-scraper-mcp/src/server.mjs"
```

## Option C: Local MIT Stdio Wrapper (Python 3.10+, zero dependencies)

```bash
claude mcp add kijiji-scraper-apify \
  -e APIFY_TOKEN="$APIFY_TOKEN" \
  -- python3 "$(pwd)/apify-kijiji-scraper-mcp/python/kijiji_apify_mcp.py"
```
