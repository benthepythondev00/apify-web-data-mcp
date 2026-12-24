# More Tools 6 MCP: Meta Ad Shot Lists, Lead Radars, Traffic & Local Data

[![More Tools 6 MCP connector](https://glama.ai/mcp/connectors/io.github.benthepythondev00/more-tools-6/badges/score.svg)](https://glama.ai/mcp/connectors/io.github.benthepythondev00/more-tools-6)

More Tools 6 MCP is a hosted Streamable HTTP server with 12 read-only tools for growth and market data. It returns Meta ad video shot lists, scored GitHub and Hacker News buying-intent leads, Instagram audience overlap, white-label client report PDFs, US building permits, Facebook Pages and posts with public contacts, Similarweb traffic, BizBuySell businesses for sale, OfferUp listings, Semrush domain overviews and Uber Eats restaurants and menus. No source login or API key is needed. Use an MCPize subscription key: Free 50 calls/month, Pro $9 for 230 calls, Business $29 for 743 calls. Every tool is hard capped at 1 to 20 rows per call.

## Remote endpoint & authentication

- **Endpoint:** `https://more-tools-6.mcpize.run/mcp` (Streamable HTTP)
- **Subscription key:** Get a key at [mcpize.com/mcp/more-tools-6](https://mcpize.com/mcp/more-tools-6) and send `Authorization: Bearer <key>`.
- **No key:** `initialize`, `tools/list` and `tools/call` without a key answer HTTP 401 `{"jsonrpc":"2.0","error":{"code":-32603,"message":"Bearer token required"},"id":null}`. The direct host `https://mcp-more-tools-6.146-59-68-85.nip.io/mcp` keeps `initialize` and `tools/list` open for inspection and requires the gateway key for `tools/call`.

```json
{
  "mcpServers": {
    "more-tools-6": {
      "url": "https://more-tools-6.mcpize.run/mcp",
      "headers": {
        "Authorization": "Bearer YOUR_MCPIZE_KEY"
      }
    }
  }
}
```

## Runnable Streamable HTTP client

Call `search_building_permits` directly with an MCPize Bearer key (Free 50 calls/month, Pro $9/230 calls, Business $29/743 calls):

```ts
const res = await fetch("https://more-tools-6.mcpize.run/mcp", {
  method: "POST",
  headers: {
    "Content-Type": "application/json",
    Accept: "application/json, text/event-stream",
    Authorization: `Bearer ${process.env.MCPIZE_API_KEY}`,
  },
  body: JSON.stringify({
    jsonrpc: "2.0",
    id: 1,
    method: "tools/call",
    params: {
      name: "search_building_permits",
      arguments: { metros: ["austin_tx"], since_days: 7, max_rows: 2, limit: 2 },
    },
  }),
});
console.log(await res.text());
```

A real call through the gateway on 2026-12-24 returned 2 building permit rows. The first row was permit `2026-153527 EP`, an Electrical Permit for a new in-ground pool at `9803 RIBELIN RANCH CT BLDG 34`, Austin, TX 78750, contractor `D.A.S Electric`, status `Active`, source portal `data.austintexas.gov`. Evidence: `mcp-servers/more-tools-6/docs/assets/gateway-call-2026-12-24.json` and `gateway-call-rows-2026-12-24.json`.

## Inspect on Glama

Browse the server's tools on [Glama (`benthepythondev00/apify-web-data-mcp`)](https://glama.ai/mcp/servers/benthepythondev00/apify-web-data-mcp) or the [More Tools 6 MCP connector](https://glama.ai/mcp/connectors/io.github.benthepythondev00/more-tools-6), and test calls online with [MCP Inspector](https://glama.ai/mcp/inspector).

## Tools & pricing

Every tool costs 1 MCPize call (Free 50/mo, Pro $9/230, Business $29/743).

| Tool | What it returns | Hard cap |
|---|---|---|
| `analyze_ad_video_shot_list` | 4-column shot list for Meta Ad Library video ads or public video URLs: hook type, cut timestamps, voiceover, on-screen text, pacing, product reveal time and optional rewritten script | 3 videos, 20 rows |
| `compare_instagram_audiences` | Pairwise overlap percent, Jaccard similarity and shared commenters for 2-3 public Instagram accounts, with optional collab-post exclusion | 3 accounts, 20 rows |
| `generate_branded_report_pdf` | Print-tested 2-page white-label client report PDF in SEO monthly, executive KPI, paid media ROAS or audit brief layout, with `pdf_url` | 1 PDF |
| `get_domain_seo_overview` | Semrush public domain overview: Authority Score, traffic history, backlinks, referring domains, ranks, keywords, competitors and AI traffic | 10 domains, 20 rows |
| `get_website_traffic` | Similarweb-modeled monthly visits, trend, global and category rank, engagement, traffic sources including GenAI share, countries and keywords | 10 domains, 20 rows |
| `scan_github_competitor_burn` | Public GitHub issues and discussions scored for competitor complaints, migration requests and broken integrations, with evidence quotes | 100 items per source, 20 rows |
| `scan_hacker_news_buying_intent` | Hacker News Ask HN, Show HN and comments (optional Lobsters) scored for buying intent, budget signals and public bio domains | 100 candidates per source, 20 rows |
| `search_building_permits` | Building permits from 18 US city open-data portals in one schema: trade, valuation, address, ZIP, contractor, status and coordinates | 20 permits |
| `search_businesses_for_sale` | BizBuySell businesses for sale: asking price, cash flow, gross revenue, location, broker phone and optional detail-page financials | 5 locations or URLs, 20 listings, 3 pages |
| `search_facebook_pages_and_posts` | Public Facebook Pages, posts, groups, events, people and videos by keyword and plain city name, with optional page email, phone, website, address and followers | 5 queries, 20 rows |
| `search_offerup_listings` | OfferUp local listings by keyword and US ZIP: price, condition, location, photo, URL, optional details and seller type | 20 listings, 5 pages |
| `search_uber_eats_restaurants` | Uber Eats restaurants and menus by city, cuisine category or store URL: ratings, addresses, coordinates, phones, hours, dishes and dish prices | 20 restaurants, 10 URLs |

## Limits and conduct

- Results are limited to 1 to 20 rows per call, with the tighter input caps in the table.
- Runs are stateless snapshots: monitor fields (`monitorId`, `monitorName`, `onlyNew`, `onlyChanges`) are never sent, so no subscriber shares monitor state.
- Each call runs one upstream Apify Actor with fixed memory (512 MB, or 1024 MB for Similarweb and BizBuySell), a 180 s timeout (240 s on slower browser-backed tools) and a charge cap of $0.50 ($1.00 for Instagram and BizBuySell).
- Read-only tools. Public data only. No source login, cookie or API key is needed, and no affiliation with any source site is claimed.

## Registry

- Official MCP Registry name: `io.github.benthepythondev00/more-tools-6`
- Version: `1.0.0`
- Website: https://mcpize.com/mcp/more-tools-6
- Author: benthepythondev (https://apify.com/benthepythondev)
