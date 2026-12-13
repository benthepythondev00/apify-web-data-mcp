# SocialBlade Creator Stats MCP: YouTube, TikTok, Instagram & Twitch

[![SocialBlade Creator Stats MCP connector](https://glama.ai/mcp/connectors/io.github.benthepythondev00/socialblade-creator-stats/badges/score.svg)](https://glama.ai/mcp/connectors/io.github.benthepythondev00/socialblade-creator-stats)

SocialBlade Creator Stats MCP is a hosted Streamable HTTP server with 5 read-only tools for YouTube, TikTok, Instagram, Twitch, and Bluesky creator analytics, growth history, and suspicious spike detection. Pay per call without an account via x402 ($0.01 USDC on Base, HTTP 402), or use an MCPize subscription key (Free 100 calls/month, Pro $9/1,000, Business $29/5,000).

## Remote endpoint & authentication

- **Endpoint:** `https://socialblade-creator-stats.mcpize.run/mcp` (Streamable HTTP)
- **Keyless x402:** Call without an `Authorization` header to receive an HTTP 402 challenge priced at **$0.01 USDC on Base** per call across all 5 tools.
- **Subscription key:** Get a key at [mcpize.com/mcp/socialblade-creator-stats](https://mcpize.com/mcp/socialblade-creator-stats) and send `Authorization: Bearer <key>`.

```json
{
  "mcpServers": {
    "socialblade-creator-stats": {
      "url": "https://socialblade-creator-stats.mcpize.run/mcp",
      "headers": {
        "Authorization": "Bearer YOUR_MCPIZE_KEY"
      }
    }
  }
}
```

## Runnable x402 pay-per-call client (`x402-fetch` + `viem`)

Call `get_creator_stats` without an API key or account. The `BigInt(10_000)` cap refuses any payment above **$0.01 USDC** (6 decimals on Base):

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
const res = await fetchWithPay("https://socialblade-creator-stats.mcpize.run/mcp", {
  method: "POST",
  headers: { "Content-Type": "application/json", Accept: "application/json, text/event-stream" },
  body: JSON.stringify({ jsonrpc: "2.0", id: 1, method: "tools/call", params: { name: "get_creator_stats", arguments: { profiles: ["@mkbhd"] } } }),
});
console.log(await res.text());
```

## Inspect on Glama

Browse the server's tools and quality score on [Glama (`benthepythondev00/apify-web-data-mcp`)](https://glama.ai/mcp/servers/benthepythondev00/apify-web-data-mcp) or the [SocialBlade Creator Stats connector](https://glama.ai/mcp/connectors/io.github.benthepythondev00/socialblade-creator-stats), and test calls online with [MCP Inspector](https://glama.ai/mcp/inspector).

## Tools & per-tool pricing

| Tool | What it returns | Price per call | Hard cap |
|---|---|---|---|
| `get_creator_stats` | SocialBlade grade, ranks, 15-day daily history, 7/30/90-day gains and spike dates for YouTube, TikTok, Instagram & Twitch | $0.01 USDC (x402) or 1 MCPize call | 10 profiles |
| `get_top_creators` | SocialBlade top creator rankings worldwide, by YouTube country or by category | $0.01 USDC (x402) or 1 MCPize call | 100 creators |
| `get_twitch_channels` | Twitch channel profiles, live status, viewers, game, partner/affiliate and recent videos | $0.01 USDC (x402) or 1 MCPize call | 10 channels, 30 videos/ch |
| `get_bluesky` | Public Bluesky profile, posts, followers, follows or post search | $0.01 USDC (x402) or 1 MCPize call | 10 handles, 50 records |
| `get_instagram_videos` | Direct MP4 links, likes, comments and caption for public Instagram reels & video posts | $0.01 USDC (x402) or 1 MCPize call | 10 post links |

## Plans

| Plan | Quota & price | Effective cost per call |
|---|---|---|
| x402 pay-per-call | No account or API key; HTTP 402 | $0.01 USDC on Base |
| Free | 100 calls / month ($0) | $0 |
| Pro | 1,000 calls / month ($9/mo) | $0.009 |
| Business | 5,000 calls / month ($29/mo) | ~$0.006 |

## FAQ

### Can an agent call SocialBlade Creator Stats without creating an account?
Yes. Calling `https://socialblade-creator-stats.mcpize.run/mcp` without an `Authorization` header returns an HTTP 402 x402 payment challenge for $0.01 USDC on Base.

### Does batching multiple creators cost more than one call?
No. One tool call counts as 1 x402 payment ($0.01 USDC) or 1 MCPize subscription call regardless of batch size (up to 10 profiles in `get_creator_stats` or 100 ranked creators in `get_top_creators`).

## Links

- MCPize listing & API keys: [mcpize.com/mcp/socialblade-creator-stats](https://mcpize.com/mcp/socialblade-creator-stats)
- Official MCP Registry: `io.github.benthepythondev00/socialblade-creator-stats`
- Glama MCP Connector: [glama.ai/mcp/connectors/io.github.benthepythondev00/socialblade-creator-stats](https://glama.ai/mcp/connectors/io.github.benthepythondev00/socialblade-creator-stats)
