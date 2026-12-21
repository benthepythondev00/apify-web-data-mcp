# SocialBlade Creator Stats: Influencer Vetting & Creator Analytics

Hosted remote MCP server with 18 read-only tools for creator analytics and public content research. It returns SocialBlade grade, ranks, 15-day daily history, 7/30/90-day gains and spike dates for YouTube, TikTok, Instagram and Twitch creators, plus public data from Snapchat, X, Pinterest, dev.to, Europeana, MangaDex, the Met, NASA and PeerTube.

Endpoint: https://socialblade-creator-stats.mcpize.run/mcp

## Connect

Add the remote endpoint as a Streamable HTTP MCP server:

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

The `Authorization` header is optional. Calling without a header returns an HTTP 402 x402 challenge for $0.01 USDC on Base per tool call, so an agent can pay per call without an account or API key. A Free, Pro or Business MCPize key is the subscription alternative.

## Tools (18, read-only)

Creator analytics:

- `get_creator_stats`: grade, ranks, 15-day daily history, 7/30/90-day gains and spike dates for 1 to 10 YouTube, TikTok, Instagram or Twitch creators per call.
- `get_top_creators`: SocialBlade ranking lists worldwide, by YouTube country or category, and for TikTok, Instagram and Twitch, up to 100 creators per call.
- `get_instagram_videos`: direct MP4 links, likes, comments and captions for public Instagram reels and video posts.
- `get_snapchat_profile`: public Snapchat subscriber count, bio, category, snapcode and highlight counts.
- `get_snapchat_stories`: active public Snapchat stories and curated highlights with media URLs.
- `get_x_profile`: public X profile details and recent posts without login.
- `get_x_post`: X post text, counts, media, hashtags and author by link or id.
- `search_pinterest`: ranked Pinterest keyword results with images, destination links and saves.
- `get_pinterest_pins`: pins from boards, profiles, pin links or searches.
- `get_pinterest_profile`: public Pinterest profiles with followers, pins, boards and bio.

Content research:

- `get_devto_latest_articles`, `get_devto_top_articles`, `get_devto_top_articles_by_org`: newest and top dev.to articles with author, tags, URL and cover image.
- `search_europeana`: Europeana cultural heritage records with title, type, country, year and rights.
- `list_metmuseum_departments`: the 19 Metropolitan Museum of Art departments and their ids.
- `search_nasa_images`: NASA Image and Video Library items with title, NASA id, media type and asset links.
- `search_peertube_videos`: PeerTube federated video search with channel, duration, views and engagement.
- `search_mangadex_titles`: MangaDex title search with localized names, status, year, content rating, tags and source links.

## Pricing

- x402 pay-per-call: $0.01 USDC on Base per tool call, no account or API key.
- Free: 50 calls per month.
- Pro: $9 per month.
- Business: $29 per month.

Each tool call counts as one call or one x402 payment regardless of batch size inside the tool caps. The live [MCPize listing](https://mcpize.com/mcp/socialblade-creator-stats) shows the current monthly quotas and card checkout. Every call also arrives with hard item caps, so one call cannot return more than 10 profiles, 10 links, 50 records or 100 ranked creators depending on the tool.

## Example prompts

- "Get SocialBlade stats for @mkbhd and show the last 15 days of subscribers."
- "Compare the 30-day growth and spike dates for these three YouTube channels."
- "Show the top 50 gaming YouTube channels in the United States."
- "Pull the latest public Snapchat profile for @khaby.lame."

## FAQ

### How can an AI agent pull SocialBlade creator stats without an API key?

Call `https://socialblade-creator-stats.mcpize.run/mcp` without an `Authorization` header. The server answers an HTTP 402 x402 challenge priced at $0.01 USDC on Base per tool call.

### How much does one call cost?

Each tool call is either one MCPize plan call (Free 50 calls per month, Pro $9 per month, Business $29 per month) or $0.01 USDC on Base through x402. Batching 10 creators in one `get_creator_stats` call counts as one call.

### What does `get_creator_stats` return?

By default it returns a compact 12-field record per creator: input, status, reason, platform, username, display_name, profile_url, audience_count, audience_gain_7d, audience_gain_30d, audience_spike_dates and spike_summary. Pass `fields: ["all"]` to get grade, ranks, totals, daily history and 7/30/90-day gains.

### What happens when SocialBlade does not track a creator or Instagram history is requested?

Each record carries a status: `ok`, `not_tracked`, `blocked` or `bad_link`, with a reason. Instagram returns current numbers and engagement rate but its daily history is `null` because SocialBlade requires a login for Instagram history.

### How is this different from the SocialBlade Business API or HypeAuditor?

There are no annual contracts or prepaid credit packs. The server returns public SocialBlade metrics, grades, ranks and growth spike dates, and it does not return private audience demographics. Pricing is per call at $0.01 USDC on Base or from $9 per month on MCPize.

## Data attribution

Rows credit their source where the upstream API provides it. This is an independent server by benthepythondev and is not affiliated with or endorsed by SocialBlade, Instagram, Snapchat, X, Pinterest, dev.to, Europeana, MangaDex, the Metropolitan Museum of Art, NASA or PeerTube. It reads public pages and public APIs only and needs no login or cookies for the source sites.

## Links

- [MCPize listing and API keys](https://mcpize.com/mcp/socialblade-creator-stats)
- [Source repository](https://github.com/benthepythondev00/socialblade-creator-stats)
- [Official MCP Registry](https://registry.modelcontextprotocol.io/v0/servers?search=io.github.benthepythondev00/socialblade-creator-stats) entry `io.github.benthepythondev00/socialblade-creator-stats`
- [Glama connector](https://glama.ai/mcp/connectors/io.github.benthepythondev00/socialblade-creator-stats)
