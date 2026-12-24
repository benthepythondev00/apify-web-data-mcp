# SocialBlade Creator Stats MCP: YouTube, TikTok, Instagram & Twitch

[![SocialBlade Creator Stats MCP connector](https://glama.ai/mcp/connectors/io.github.benthepythondev00/socialblade-creator-stats/badges/score.svg)](https://glama.ai/mcp/connectors/io.github.benthepythondev00/socialblade-creator-stats)

SocialBlade Creator Stats MCP is a hosted Streamable HTTP server with 18 read-only tools for creator analytics and content research across SocialBlade (YouTube, TikTok, Instagram, Twitch), Instagram, Snapchat, X, Pinterest, dev.to, Europeana, MangaDex manga titles, the Met, NASA and PeerTube. Pay per call without an account via x402 ($0.01 USDC on Base, HTTP 402), or use an MCPize subscription key (Free 50 calls/month, Pro $9/1,111, Business $29/3,580).

## Remote endpoint & authentication

- **Endpoint:** `https://socialblade-creator-stats.mcpize.run/mcp` (Streamable HTTP)
- **Keyless x402:** Call without an `Authorization` header to receive an HTTP 402 challenge priced at **$0.01 USDC on Base** per call across all 18 tools.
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
| `get_creator_stats` | SocialBlade grade, ranks, ~15-day daily history for YouTube, TikTok and Twitch, current numbers only for Instagram (no daily history without SocialBlade login), 7/30-day gains and spike dates | $0.01 USDC (x402) or 1 MCPize call | 10 profiles |
| `get_top_creators` | SocialBlade top creator rankings worldwide, by YouTube country or by category | $0.01 USDC (x402) or 1 MCPize call | 100 creators |
| `get_instagram_videos` | Direct MP4 links, likes, comments and caption for public Instagram reels & video posts | $0.01 USDC (x402) or 1 MCPize call | 10 post links |
| `get_snapchat_profile` | Public Snapchat creator profiles with subscriber count, bio, category, snapcode and highlight counts | $0.01 USDC (x402) or 1 MCPize call | 10 profiles |
| `get_snapchat_stories` | Active public Snapchat stories and curated highlights with media URLs and publish time | $0.01 USDC (x402) or 1 MCPize call | 10 profiles, 50 snaps |
| `get_x_profile` | X (Twitter) profiles without login, followers, bio, verification and latest posts | $0.01 USDC (x402) or 1 MCPize call | 10 profiles |
| `get_x_post` | X posts by link or id with text, counts, media, hashtags and author | $0.01 USDC (x402) or 1 MCPize call | 10 posts |
| `search_pinterest` | Ranked Pinterest keyword search results with images, destination links, saves and creator followers | $0.01 USDC (x402) or 1 MCPize call | 10 queries, 50 pins |
| `get_pinterest_pins` | Pinterest pins from boards, profiles, pin links or searches, with optional comment and share counts | $0.01 USDC (x402) or 1 MCPize call | 10 targets, 50 pins |
| `get_pinterest_profile` | Public Pinterest profiles with followers, pins, boards, bio and verification | $0.01 USDC (x402) or 1 MCPize call | 10 profiles |
| `get_devto_latest_articles` | Newest dev.to articles with author, title, tags, URL and publish time | $0.01 USDC (x402) or 1 MCPize call | 50 articles |
| `get_devto_top_articles` | Popular dev.to articles of the last 7 days with tag list and cover image | $0.01 USDC (x402) or 1 MCPize call | 50 articles |
| `get_devto_top_articles_by_org` | Popular dev.to articles of the last 7 days with organization name and slug | $0.01 USDC (x402) or 1 MCPize call | 50 articles |
| `search_europeana` | Europeana cultural heritage search records with title, type, country, year, rights and provider | $0.01 USDC (x402) or 1 MCPize call | 50 records |
| `list_metmuseum_departments` | Metropolitan Museum of Art departments and department ids | $0.01 USDC (x402) or 1 MCPize call | 50 departments |
| `search_nasa_images` | NASA Image and Video Library items with title, description, NASA id, media type and asset links | $0.01 USDC (x402) or 1 MCPize call | 50 items |
| `search_peertube_videos` | PeerTube federated video search with channel, account, duration, views and engagement | $0.01 USDC (x402) or 1 MCPize call | 50 videos |
| `search_mangadex_titles` | MangaDex manga title search: `manga_id`, localized `title` and `alternative_titles`, description, status, year, content rating, tags, dates and `manga_url` | $0.01 USDC (x402) or 1 MCPize call | 50 titles |

## Plans

| Plan | Quota & price | Effective cost per call |
|---|---|---|
| x402 pay-per-call | No account or API key; HTTP 402 | $0.01 USDC on Base |
| Free | 50 calls / month ($0) | $0 |
| Pro | 1,111 calls / month ($9/mo) | $0.0081 |
| Business | 3,580 calls / month ($29/mo) | $0.0081 |

## Limits and caveats

- **Tool limits:** 10 profiles per `get_creator_stats` call; 100 creators per `get_top_creators` call; `get_instagram_videos` takes up to 10 post links and 10 usernames per call with `max_posts_per_profile` 1-50 (default 10), and Instagram links expire at `expiresAt` in about 32 to 36 hours; content-search tools return up to 50 records per call.
- **History:** YouTube, TikTok and Twitch include about 15 days of daily history, which is what SocialBlade shows logged-out visitors, so 30 and 90-day gains are often `null`. Instagram returns current numbers and engagement rate without daily history because SocialBlade requires login for Instagram history.
- **Fake followers and demographics:** the server does not detect fake followers. `spike_summary` flags days whose gain was over 3 times the creator's median daily gain; a spike can come from a viral video or from bought followers, so treat it as a reason to look closer, not a verdict. It has no fake-follower score and no audience demographics (age, gender or location of followers).

## FAQ

### Can an agent call SocialBlade Creator Stats without creating an account?
Yes. Calling `https://socialblade-creator-stats.mcpize.run/mcp` without an `Authorization` header returns an HTTP 402 x402 payment challenge for $0.01 USDC on Base.

### Does batching multiple creators cost more than one call?
No. One tool call counts as 1 x402 payment ($0.01 USDC) or 1 MCPize subscription call regardless of batch size (up to 10 profiles in `get_creator_stats` or 100 ranked creators in `get_top_creators`).

### Does it detect fake followers?
No. `spike_summary` flags days whose gain was over 3 times the creator's median daily gain; a spike can be a viral video or bought followers, so use it as a reason to look closer, not a verdict. The server does not return a fake-follower score or audience demographics.

### Which platforms include daily history, and what are the tool limits?
YouTube, TikTok and Twitch include about 15 days of daily history; 30 and 90-day gains are often `null`. Instagram returns current numbers and engagement rate without daily history because SocialBlade requires login for Instagram history. Hard caps: 10 profiles per `get_creator_stats` call, 100 creators per `get_top_creators` call, 10 post links and 10 usernames per `get_instagram_videos` call (`max_posts_per_profile` 1-50, default 10), and 50 records per content-search call.

## Data attribution

MangaDex rows credit MangaDex as `source` and link `manga_url`; the tool reads MangaDex's public API and is not affiliated with or endorsed by MangaDex.

## Localized pages

The English listing is the canonical source. These pages carry the same facts in German, Spanish, French, Brazilian Portuguese, Japanese and Korean, with the live MCPize listing linked on every page:

- Deutsch: [Landing page](i18n/README.de.md) | [store listing payload](i18n/mcpize-listing.de.json) | [LLM summary](i18n/llms.de.txt)
- Español: [Página de inicio](i18n/README.es.md) | [metadatos de tienda](i18n/mcpize-listing.es.json) | [resumen para LLM](i18n/llms.es.txt)
- Français: [Page d'accueil](i18n/README.fr.md) | [métadonnées de boutique](i18n/mcpize-listing.fr.json) | [résumé pour LLM](i18n/llms.fr.txt)
- Português (Brasil): [Landing page](i18n/README.pt-BR.md) | [metadados de loja](i18n/mcpize-listing.pt-BR.json) | [resumo para LLM](i18n/llms.pt-BR.txt)
- 日本語: [ランディングページ](i18n/README.ja.md) | [ストア一覧メタデータ](i18n/mcpize-listing.ja.json) | [LLM 用サマリー](i18n/llms.ja.txt)
- 한국어: [랜딩 페이지](i18n/README.ko.md) | [스토어 목록 메타데이터](i18n/mcpize-listing.ko.json) | [LLM 요약](i18n/llms.ko.txt)

Structured data for each locale is in `i18n/schema.<locale>.jsonld`, the alternate URL map is in [i18n/hreflang.json](i18n/hreflang.json), and the canonical facts and validation command are in [i18n/manifest.json](i18n/manifest.json). Check the pack with `python3 scripts/socialblade_i18n.py --check`.

## Links

- MCPize listing & API keys: [mcpize.com/mcp/socialblade-creator-stats](https://mcpize.com/mcp/socialblade-creator-stats)
- Official MCP Registry: `io.github.benthepythondev00/socialblade-creator-stats`
- Glama MCP Connector: [glama.ai/mcp/connectors/io.github.benthepythondev00/socialblade-creator-stats](https://glama.ai/mcp/connectors/io.github.benthepythondev00/socialblade-creator-stats)
