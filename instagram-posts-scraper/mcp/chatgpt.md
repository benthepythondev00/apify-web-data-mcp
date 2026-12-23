# ChatGPT and OpenAI Responses API setup

## ChatGPT Developer Mode (Remote MCP)

1. Open ChatGPT Settings, Connectors, then Create Connector.
2. Set the MCP Server URL to `https://mcp.apify.com/?tools=benthepythondev/instagram-posts-scraper`.
3. Authenticate with Apify OAuth or pass `Authorization: Bearer YOUR_APIFY_TOKEN`.
4. Ask ChatGPT to run `benthepythondev--instagram-posts-scraper` on any public handle, for example `natgeo`.

## OpenAI Responses API

Use `mcp/chatgpt-responses-api.json` with `https://api.openai.com/v1/responses`:

```bash
curl https://api.openai.com/v1/responses \
  -H "Authorization: Bearer $OPENAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d "$(sed "s/YOUR_APIFY_TOKEN/$APIFY_TOKEN/" mcp/chatgpt-responses-api.json)"
```
