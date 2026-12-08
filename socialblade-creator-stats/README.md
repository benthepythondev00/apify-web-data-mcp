# SocialBlade Creator Stats MCP: YouTube, TikTok & Instagram

SocialBlade Creator Stats MCP is a hosted Streamable HTTP server with 5 tools for YouTube, TikTok, Instagram, Twitch, and Bluesky creator analytics, growth history, and suspicious spike detection. Use 100 free calls/month on MCPize (Pro $9/1,000, Business $29/5,000) or keyless x402 pay-per-call at $0.01 USDC on Base with hard item caps and no scraping setup.

## Connect

Connect with an [MCPize API key](https://mcpize.com/mcp/socialblade-creator-stats?utm_source=pulsemcp&utm_medium=directory) or call the endpoint without a key to receive an HTTP 402 Base USDC x402 payment challenge:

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

## Tools, per-call cost & hard caps

Every tool costs 1 MCPize call (Free 100/mo, Pro $9/1,000, Business $29/5,000) or $0.01 USDC on Base via x402. `get_creator_stats` returns a compact 12-field default record and accepts `fields` (pass `fields: ["all"]` for full output) and `limit` (1-90 days of history).

| Tool | Platforms / Data | Hard cap per call | Compact controls |
|---|---|---|---|
| `get_creator_stats` | YouTube, TikTok, Instagram & Twitch growth and spike dates | Max 10 profiles | `fields`, `limit` (1-90), `include_history` |
| `get_top_creators` | SocialBlade top creator rankings by country or category | Max 100 creators | `limit` |
| `get_twitch_channels` | Twitch profiles, live viewer status & recent videos | Max 10 channels, 30 videos/ch | `recent_videos` (default 5) |
| `get_bluesky` | Public Bluesky profiles, posts, followers & search | Max 10 handles/terms, 50 records | `limit` |
| `get_instagram_videos` | Direct MP4 links for public Instagram reels & video posts | Max 10 post links | Single-purpose compact rows |

## Compact JSON sample (`get_creator_stats`)

```json
[
  {
    "input": "@mkbhd",
    "status": "ok",
    "reason": null,
    "platform": "youtube",
    "username": "mkbhd",
    "display_name": "Marques Brownlee",
    "profile_url": "https://socialblade.com/youtube/handle/mkbhd",
    "audience_count": 21500000,
    "audience_gain_7d": 0,
    "audience_gain_30d": null,
    "audience_spike_dates": [],
    "spike_summary": "views stable over 30d"
  }
]
```

## How it compares to Firecrawl and Apify MCP

Firecrawl and Apify MCP scrape raw HTML pages that bloat agent context windows and break when creator stat tables change layout. SocialBlade Creator Stats MCP returns a compact 12-field JSON record with structured status codes (`ok`, `not_tracked`, `blocked`, `bad_link`), explicit `fields` and `limit` filtering, strict OpenAI/Claude/Cursor tool schemas, and fixed per-call pricing.

## FAQ

### How do I pull SocialBlade creator stats in Claude or Cursor?
Add `https://socialblade-creator-stats.mcpize.run/mcp` as a Streamable HTTP server with an [MCPize key](https://mcpize.com/mcp/socialblade-creator-stats?utm_source=pulsemcp&utm_medium=directory) or an x402 Base USDC wallet. Call `get_creator_stats` with handles such as `["@mkbhd"]` to get compact JSON with 7-day and 30-day gains and spike dates.

### How much does a call cost?
The MCPize Free tier includes 100 calls/month, Pro is $9/month for 1,000 calls, and Business is $29/month for 5,000 calls. Agents without an account can pay per call at $0.01 USDC on Base via x402, with hard caps of 10 profiles or 100 ranked creators per call.

### How is this different from Firecrawl or Apify MCP?
Firecrawl and Apify MCP return raw scraped pages and leave credit limits and field filtering to the caller. This server enforces hard per-call caps, returns a compact 12-key default record with `fields` and `limit` controls, and reports explicit per-creator status instead of crashing on untracked handles.
