# Claude Code MCP Setup

## Option 1: Local MIT stdio wrapper (Node.js)

```bash
claude mcp add cars-com-scraper \
  -e APIFY_TOKEN=YOUR_APIFY_TOKEN \
  -- node "/ABSOLUTE/PATH/TO/cars-com-scraper-mcp/src/server.mjs"
```

## Option 2: Local MIT stdio wrapper (Python)

```bash
claude mcp add cars-com-scraper \
  -e APIFY_TOKEN=YOUR_APIFY_TOKEN \
  -- python3 "/ABSOLUTE/PATH/TO/cars-com-scraper-mcp/python/cars_com_mcp.py"
```

## Option 3: Hosted Apify MCP (Streamable HTTP, zero local clone)

```bash
claude mcp add --transport http cars-com-scraper \
  "https://mcp.apify.com/?actors=benthepythondev/cars-com-scraper" \
  --header "Authorization: Bearer YOUR_APIFY_TOKEN"
```

Verify the connection:

```bash
claude mcp list
```
