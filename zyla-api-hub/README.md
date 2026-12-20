# Zyla API Hub Catalogue MCP Server

Hosted Streamable HTTP MCP wrapper for the 38 public Zyla API Hub data APIs published by benthepythondev, across 43 endpoints.

- Endpoint: `https://listingrail.com/zyla/mcp`
- Catalogue, OpenAPI 3.1 specs and pricing: https://listingrail.com/zyla/
- APIs.json: https://listingrail.com/zyla/apis.json

`initialize`, `tools/list` and the free `list_zyla_apis` tool need no key. Each `zyla_*` tool maps one Zyla endpoint and its query parameters; `tools/call` forwards your own Zyla API Hub key from the `Authorization: Bearer <key>` header to the same Zyla gateway URL shown in the endpoint's OpenAPI spec and bills the call on your Zyla plan. Failed calls are free.

```json
{
  "mcpServers": {
    "zyla-api-hub": {
      "type": "http",
      "url": "https://listingrail.com/zyla/mcp",
      "headers": { "Authorization": "Bearer YOUR_ZYLA_API_KEY" }
    }
  }
}
```

Tools cover Zillow property search and details, Redfin, HotPads and Zumper listings, APEC, ATS, Wellfound, YC, Working Nomads, StepStone, Relocate.me and Arbeitsagentur jobs, TikTok profiles, trending videos and Creative Center ads, Facebook profiles and posts, Instagram highlights and reels, Threads and X profiles, Best Buy prices, Cars.com listings, NHTSA vehicle recalls, Google Images and Trends, expired domains, hreflang tags, technographics, favicon extraction, branded report PDFs, DOAJ journals, FIRST EPSS scores and US Secretary of State new business filings.
