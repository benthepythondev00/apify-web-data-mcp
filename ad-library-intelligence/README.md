# Ad Library Intelligence MCP: Meta, Google & LinkedIn Competitor Ads

[![Ad Library Intelligence MCP connector](https://glama.ai/mcp/connectors/io.github.benthepythondev00/ad-library-intelligence/badges/score.svg)](https://glama.ai/mcp/connectors/io.github.benthepythondev00/ad-library-intelligence)

Ad Library Intelligence MCP is a hosted Streamable HTTP server with 8 read-only tools for querying the Meta Ad Library (Facebook and Instagram), Google Ads Transparency Center, LinkedIn Ad Library, publisher `ads.txt`, mobile `app-ads.txt`, Framer Marketplace, Openverse media, and Substack newsletters. Every tool enforces hard per-call item caps and needs no platform login or cookies. Pay per call without an account via x402 ($0.01 USDC on Base, HTTP 402), or use an MCPize subscription key (Free 100 calls/month, Pro $9/1,000, Business $29/5,000).

## Remote endpoint & authentication

- **Endpoint:** `https://ad-library-intelligence.mcpize.run/mcp` (Streamable HTTP)
- **Keyless x402:** Call without an `Authorization` header to receive an HTTP 402 challenge priced at **$0.01 USDC on Base** per call across all 8 tools.
- **Subscription key:** Get a key at [mcpize.com/mcp/ad-library-intelligence](https://mcpize.com/mcp/ad-library-intelligence) and send `Authorization: Bearer <key>`.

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

## Runnable Streamable HTTP client

Call `search_google_ads_transparency` directly with an MCPize Bearer key (Free 100 calls/month, Pro $9/1,000, Business $29/5,000):

```ts
const res = await fetch("https://ad-library-intelligence.mcpize.run/mcp", {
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
    params: { name: "search_google_ads_transparency", arguments: { queries: ["nike.com"], region: "US", limit: 10 } },
  }),
});
console.log(await res.text());
```

## Runnable x402 pay-per-call client (`x402-fetch` + `viem`)

Call `search_meta_ads` without an API key or account. The `BigInt(10_000)` cap refuses any payment above **$0.01 USDC** (6 decimals on Base):

```ts
// npm install x402-fetch viem
import { wrapFetchWithPayment } from "x402-fetch";
import { createWalletClient, http } from "viem";
import { privateKeyToAccount } from "viem/accounts";
import { base } from "viem/chains";

const wallet = createWalletClient({
  account: privateKeyToAccount(process.env.PRIVATE_KEY as `0x${string}`),
  chain: base,
  transport: http(),
});
const fetchWithPay = wrapFetchWithPayment(fetch, wallet, BigInt(10_000)); // max $0.01 USDC
const res = await fetchWithPay("https://ad-library-intelligence.mcpize.run/mcp", {
  method: "POST",
  headers: { "Content-Type": "application/json", Accept: "application/json, text/event-stream" },
  body: JSON.stringify({ jsonrpc: "2.0", id: 1, method: "tools/call", params: { name: "search_meta_ads", arguments: { keyword: "nike", limit: 5 } } }),
});
console.log(await res.text());
```

## Inspect on Glama

Browse the server's tools and quality score on [Glama (`benthepythondev00/apify-web-data-mcp`)](https://glama.ai/mcp/servers/benthepythondev00/apify-web-data-mcp) or the [Ad Library Intelligence connector](https://glama.ai/mcp/connectors/io.github.benthepythondev00/ad-library-intelligence), and test calls online with [MCP Inspector](https://glama.ai/mcp/inspector).

## Tools & per-tool pricing

| Tool | What it returns | Price per call | Hard cap |
|---|---|---|---|
| `search_meta_ads` | Meta (Facebook & Instagram) Ad Library creatives by keyword or Page ID | $0.01 USDC (x402) or 1 MCPize call | 50 ads |
| `search_google_ads_transparency` | Google Ads Transparency Center creatives by domain, brand or advertiser ID | $0.01 USDC (x402) or 1 MCPize call | 10 queries, 50 ads/query |
| `search_linkedin_ads` | LinkedIn Ad Library creatives by advertiser or keyword | $0.01 USDC (x402) or 1 MCPize call | 10 targets, 50 ads |
| `get_ads_txt` | Publisher `ads.txt` authorized ad-system seller records | $0.01 USDC (x402) or 1 MCPize call | 10 domains, 50 records/domain |
| `get_app_ads_txt` | Mobile developer `app-ads.txt` authorized in-app ad sellers | $0.01 USDC (x402) or 1 MCPize call | 10 domains, 50 records/domain |
| `search_framer_marketplace` | Framer Marketplace templates, plugins and components | $0.01 USDC (x402) or 1 MCPize call | 10 URLs, 50 items/page |
| `search_openverse_media` | Openly licensed images and audio from Openverse | $0.01 USDC (x402) or 1 MCPize call | 50 items |
| `get_substack_posts` | Latest posts from public Substack newsletters | $0.01 USDC (x402) or 1 MCPize call | 10 publications, 50 posts/pub |

## Plans

| Plan | Quota & price | Effective cost per call |
|---|---|---|
| x402 pay-per-call | No account or API key; HTTP 402 | $0.01 USDC on Base |
| Free | 100 calls / month ($0) | $0 |
| Pro | 1,000 calls / month ($9/mo) | $0.009 |
| Business | 5,000 calls / month ($29/mo) | ~$0.006 |

## FAQ

### Do I need Meta, Google, or LinkedIn developer credentials?
No. All 8 tools read public transparency libraries and files without platform OAuth, login, or cookies.

### How is usage billed per tool call?
Each tool call counts as 1 x402 payment ($0.01 USDC on Base) or 1 MCPize subscription call regardless of how many ads (up to 50) or domains (up to 10) it returns.

### Can an agent call Ad Library Intelligence without creating an account?
Yes. Calling `https://ad-library-intelligence.mcpize.run/mcp` without an `Authorization` header returns an HTTP 402 x402 payment challenge for $0.01 USDC on Base.

## Links

- MCPize listing & API keys: [mcpize.com/mcp/ad-library-intelligence](https://mcpize.com/mcp/ad-library-intelligence)
- Official MCP Registry: `io.github.benthepythondev00/ad-library-intelligence`
- Glama MCP Connector: [glama.ai/mcp/connectors/io.github.benthepythondev00/ad-library-intelligence](https://glama.ai/mcp/connectors/io.github.benthepythondev00/ad-library-intelligence)
