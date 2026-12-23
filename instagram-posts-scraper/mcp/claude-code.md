# Claude Code setup

Add the hosted Apify MCP server for `benthepythondev/instagram-posts-scraper` in one command:

```bash
claude mcp add --transport http instagram-posts-scraper \
  "https://mcp.apify.com/?tools=benthepythondev/instagram-posts-scraper" \
  --header "Authorization: Bearer $APIFY_TOKEN"
```

Or run the open-source MIT local stdio wrapper from this repository:

```bash
APIFY_TOKEN="YOUR_APIFY_TOKEN" claude mcp add instagram-posts-local -- \
  node /absolute/path/to/mcp-wrapper/server.mjs
```

Get your Apify API token from [Apify Console Integrations](https://console.apify.com/settings/integrations).
