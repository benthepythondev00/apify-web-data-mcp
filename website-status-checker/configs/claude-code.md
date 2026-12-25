# Claude Code MCP Setup

Add the local Node.js stdio server to Claude Code:

```bash
claude mcp add apify-website-status-checker \
  -e APIFY_TOKEN=YOUR_APIFY_TOKEN \
  -- node "/ABSOLUTE/PATH/TO/apify-website-status-checker-mcp/src/server.mjs"
```

Or use the zero-dependency Python runtime:

```bash
claude mcp add apify-website-status-checker \
  -e APIFY_TOKEN=YOUR_APIFY_TOKEN \
  -- python3 "/ABSOLUTE/PATH/TO/apify-website-status-checker-mcp/python/website_status_checker_apify_mcp.py"
```

Or connect directly to Hosted Apify MCP without cloning:

```bash
claude mcp add --transport http apify-website-status-checker \
  "https://mcp.apify.com/?actors=benthepythondev/website-status-checker" \
  --header "Authorization: Bearer YOUR_APIFY_TOKEN"
```
