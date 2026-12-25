# Claude Code CLI setup for Rent.com Scraper MCP

## Option 1: Local MIT stdio server (Node.js >= 18)

```bash
claude mcp add apify-rent-com-scraper \
  -e APIFY_TOKEN=YOUR_APIFY_TOKEN \
  -- node "/ABSOLUTE/PATH/TO/apify-rent-com-scraper-mcp/src/server.mjs"
```

## Option 2: Local MIT stdio server (Python >= 3.10)

```bash
claude mcp add apify-rent-com-scraper \
  -e APIFY_TOKEN=YOUR_APIFY_TOKEN \
  -- python3 "/ABSOLUTE/PATH/TO/apify-rent-com-scraper-mcp/python/rent_com_apify_mcp.py"
```

## Option 3: Hosted Apify MCP (Streamable HTTP, zero local install)

```bash
claude mcp add --transport http apify-rent-com-scraper \
  "https://mcp.apify.com/?actors=benthepythondev/rent-com-scraper" \
  --header "Authorization: Bearer YOUR_APIFY_TOKEN"
```
