# MCP client configurations

All files in this folder connect to the hosted Apify MCP endpoint for `benthepythondev/instagram-posts-scraper`:

- Endpoint: `https://mcp.apify.com/?tools=benthepythondev/instagram-posts-scraper`
- Primary tool: `benthepythondev--instagram-posts-scraper`
- Helper tools: `get-actor-run`, `get-dataset-items`, `get-key-value-store-record`, `abort-actor-run`
- Apify Actor page: https://apify.com/benthepythondev/instagram-posts-scraper

## Files

| File | Client |
| --- | --- |
| `../mcp.json` | Generic Streamable HTTP MCP config |
| `claude-desktop.json` | Claude Desktop via `mcp-remote` |
| `cursor.mcp.json` | Cursor `.cursor/mcp.json` |
| `claude-code.md` | Claude Code CLI `claude mcp add` commands (hosted and local wrapper) |
| `chatgpt.md` | ChatGPT Developer Mode and OpenAI Responses API steps |
| `chatgpt-responses-api.json` | Copy-paste OpenAI Responses API JSON payload |
| `../mcp-wrapper/server.mjs` | Self-hosted MIT stdio MCP wrapper for Node.js 18+ |
