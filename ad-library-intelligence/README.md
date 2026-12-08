# Ad Library Intelligence MCP: Meta, Google & LinkedIn Ads

Ad Library Intelligence MCP is a hosted Streamable HTTP server with 8 tools for querying Meta Ad Library, Google Ads Transparency Center, LinkedIn Ad Library, publisher ads.txt, app-ads.txt, Framer Marketplace, Openverse media, and Substack posts. Every call costs 1 MCPize credit (Free 100 calls/month, Pro $9/1,000, Business $29/5,000) with hard item caps and no scraping setup.

## Connect

Get an API key on [MCPize](https://mcpize.com/mcp/ad-library-intelligence?utm_source=pulsemcp&utm_medium=directory) and add this server to Claude Code, Cursor, or any Streamable HTTP MCP client:

```json
{
  "mcpServers": {
    "ad-library-intelligence": {
      "url": "https://ad-library-intelligence.mcpize.run/mcp",
      "headers": {
        "Authorization": "Bearer YOUR_MCPIZE_KEY"
      }
    }
  }
}
```

## Tools, per-call cost & hard caps

Every tool costs 1 MCPize call (Free 100/mo, Pro $9/1,000, Business $29/5,000) and enforces a hard per-call item cap so an agent cannot burn credits or overflow its context window. Leave `include_details=false` and `include_content=false` (the defaults) for compact metadata rows.

| Tool | Platforms / Data | Hard cap per call | Compact controls |
|---|---|---|---|
| `search_meta_ads` | Meta (Facebook & Instagram) Ad Library | Max 50 ads | `limit` |
| `search_google_ads_transparency` | Google Ads Transparency Center | Max 10 queries, 50 ads/query | `limit`, `include_details=false` |
| `search_linkedin_ads` | LinkedIn Ad Library | Max 10 advertisers/keywords, 50 ads | `limit`, `include_details=false` |
| `get_ads_txt` | Publisher `ads.txt` authorized sellers | Max 10 domains, 50 records/domain | `limit` |
| `get_app_ads_txt` | Mobile `app-ads.txt` authorized sellers | Max 10 domains, 50 records/domain | `limit` |
| `search_framer_marketplace` | Framer templates, plugins & components | Max 10 URLs, 50 items/page | `limit` |
| `search_openverse_media` | Openly licensed images and audio | Max 50 results | `limit` |
| `get_substack_posts` | Substack newsletter posts | Max 10 publications, 50 posts/pub | `limit`, `include_content=false` |

## Compact JSON sample (`get_ads_txt`)

```json
[
  {
    "source_url": "https://www.nytimes.com/ads.txt",
    "domain": "www.nytimes.com",
    "status_code": 200,
    "line_number": 2,
    "exchange_domain": "amazon-adsystem.com",
    "publisher_id": "3030",
    "relationship": "DIRECT"
  }
]
```

## How it compares to Firecrawl and Apify MCP

Firecrawl and Apify MCP run general web scrapers that return raw HTML or broad crawl datasets where an agent can trigger runaway credit burn or dump oversized pages into its context window. Ad Library Intelligence MCP exposes 8 narrow, schema-validated JSON tools for ad libraries and publisher seller files at a fixed 1-call price with enforced caps, strict OpenAI/Claude/Cursor tool schemas, and structured retry guidance on transient upstream errors.

## FAQ

### How do I pull Meta and Google Ad Library ads in Claude or Cursor?
Add `https://ad-library-intelligence.mcpize.run/mcp` as a Streamable HTTP server with your [MCPize key](https://mcpize.com/mcp/ad-library-intelligence?utm_source=pulsemcp&utm_medium=directory) and call `search_meta_ads` or `search_google_ads_transparency`. No browser, proxy pool, or Meta/Google ad account login is required.

### How much does a call cost?
Each tool call uses 1 MCPize credit on the Free tier (100 calls/month), Pro ($9/month for 1,000 calls, $0.009/call), or Business ($29/month for 5,000 calls, $0.0058/call). Every tool enforces hard query and item limits in the server handler so a single prompt cannot trigger unbounded billing.

### How is this different from Firecrawl or Apify MCP?
Firecrawl and Apify MCP scrape raw web pages and require extra parsing or per-actor configuration to avoid runaway crawls and token bloat. This server returns compact, normalized JSON tailored to Meta, Google, and LinkedIn ad libraries with explicit per-call cost and hard caps in every tool description.
