# Claude Code Setup for Tech Stack Detector MCP

## Option 1: Local MIT stdio server (Node.js >= 18, zero dependencies)

```bash
claude mcp add tech-stack-detector \
  -e APIFY_TOKEN=YOUR_APIFY_TOKEN \
  -- node "/ABSOLUTE/PATH/TO/tech-stack-detector-mcp/src/server.mjs"
```

## Option 2: Local MIT stdio server (Python >= 3.10, zero dependencies)

```bash
claude mcp add tech-stack-detector \
  -e APIFY_TOKEN=YOUR_APIFY_TOKEN \
  -- python3 "/ABSOLUTE/PATH/TO/tech-stack-detector-mcp/python/tech_stack_detector_mcp.py"
```

## Option 3: Hosted Apify MCP (Streamable HTTP, no local clone)

```bash
claude mcp add --transport http tech-stack-detector \
  "https://mcp.apify.com/?actors=benthepythondev/tech-stack-detector" \
  --header "Authorization: Bearer YOUR_APIFY_TOKEN"
```

Get your token at https://console.apify.com/settings/integrations and view the Actor at https://apify.com/benthepythondev/tech-stack-detector.
