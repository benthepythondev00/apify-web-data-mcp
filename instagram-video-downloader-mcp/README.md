# Instagram Video & Reels Downloader MCP: Reels, Posts & 20 Data Tools

[![Instagram Video & Reels Downloader MCP connector](https://glama.ai/mcp/connectors/io.github.benthepythondev00/instagram-video-downloader-mcp/badges/score.svg)](https://glama.ai/mcp/connectors/io.github.benthepythondev00/instagram-video-downloader-mcp)

Instagram Video & Reels Downloader MCP is a hosted Streamable HTTP server with 20 read-only tools for public Instagram post, reel and carousel data plus 16 web and data lookup tools. The Instagram tools return direct MP4 and audio URLs, full post and reel details by URL (caption, hashtags, mentions, tagged users, coauthors, location, music, alt text, cover, video and every slide URL in order), posts, comments and lightweight metadata. No Instagram login, cookie or source API key is needed. Use an MCPize subscription key: Free 50 calls/month, Pro $9 for 548 calls, Business $29 for 1,768 calls. Every tool is hard capped at 1 to 20 rows or targets per call.

## Remote endpoint & authentication

- **Endpoint:** `https://instagram-video-downloader-mcp.mcpize.run/mcp` (Streamable HTTP)
- **Subscription key:** Get a key at [mcpize.com/mcp/instagram-video-downloader-mcp](https://mcpize.com/mcp/instagram-video-downloader-mcp) and send `Authorization: Bearer <key>`.
- **No key:** A call without a key answers HTTP 401 `{"jsonrpc":"2.0","error":{"code":-32603,"message":"Bearer token required"},"id":null}`. The direct host `https://mcp-instagram-video.146-59-68-85.nip.io/mcp` keeps `initialize` and `tools/list` open for inspection and requires the gateway key for `tools/call`.

```json
{
  "mcpServers": {
    "instagram-video-downloader-mcp": {
      "url": "https://instagram-video-downloader-mcp.mcpize.run/mcp",
      "headers": {
        "Authorization": "Bearer YOUR_MCPIZE_KEY"
      }
    }
  }
}
```

## Runnable Streamable HTTP client

Call `get_instagram_carousel_media` directly with an MCPize Bearer key (Free 50 calls/month, Pro $9/548 calls, Business $29/1,768 calls):

```ts
const res = await fetch("https://instagram-video-downloader-mcp.mcpize.run/mcp", {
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
    params: { name: "get_instagram_carousel_media", arguments: { url: "https://www.instagram.com/reel/Dd9Etk7R91I/" } },
  }),
});
console.log(await res.text());
```

Real call through the gateway on 2026-12-22 returned one Nike reel row: `status` "ok", `recordType` "reel", `postId` "3998372768386637128", author `nike` (verified), 52,022 likes, 1,466 comments, music "Original audio" by nike, alt text, `imageUrl`, `videoUrl`, one MP4 slide and `scrapedAt` `2026-12-22`. Evidence: `mcp-servers/instagram-video-1/docs/assets/gateway-call-2026-12-22.json`.

## Inspect on Glama

Browse the server's tools and quality score on [Glama (`benthepythondev00/apify-web-data-mcp`)](https://glama.ai/mcp/servers/benthepythondev00/apify-web-data-mcp) or the [Instagram Video & Reels Downloader MCP connector](https://glama.ai/mcp/connectors/io.github.benthepythondev00/instagram-video-downloader-mcp), and test calls online with [MCP Inspector](https://glama.ai/mcp/inspector).

## Tools & pricing

Every tool costs 1 MCPize call (Free 50/mo, Pro $9/548, Business $29/1,768).

| Tool | What it returns | Hard cap |
|---|---|---|
| `download_instagram_video` | Public Instagram reels, video posts or /tv/ links: MP4 with sound, audio URL, thumbnail, resolution, duration, caption, likes, comments and per-slide media | 10 links |
| `get_instagram_carousel_media` | One public post or reel by link or shortcode: full details (recordType, postId, authorId, caption, postedAt, likes, comments, likesHidden, isEdited, hashtags, mentions, taggedUsers, coauthors, location, music, altText, imageUrl, videoUrl, scrapedAt) and every slide URL in order | 1 post |
| `get_instagram_reel_metadata` | Lightweight metadata for reels and posts: caption, author, likes, comments, date, thumbnail, hashtags and mentions, without MP4, audio or per-slide fields | 10 links |
| `get_instagram_comments` | Public top-level comments under posts or reels: text, author, likes, date and post link | 10 posts, 20 comments |
| `get_instagram_posts` | Public posts and reels of accounts, newest first, with caption, likes, comments, media URLs, hashtags and pagination cursor | 5 accounts, 14 posts |
| `extract_favicons` | Declared icons, apple-touch-icon, web app manifest icons, OG image and schema logo | 9 URLs |
| `extract_schema_markup` | JSON-LD, microdata, meta and Open Graph tags from pages or a sitemap | 14 pages |
| `search_doinggoodleeds_jobs` | Charity and third-sector vacancies with salary and closing date | 5 searches, 10 vacancies |
| `search_amazon_products` | Amazon products by keyword or search link: ASIN, price, exact ratings, rank and badges | 3 searches, 40 products |
| `search_flippa_listings` | Flippa marketplace search results for websites, SaaS, apps and online businesses | 3 links, 7 listings |
| `get_tiktok_creative_center` | TikTok Creative Center top ads, trending hashtags and trending videos | 3 lists, 3 countries, 20 rows |
| `search_bizquest_listings` | BizQuest regional or category search pages for businesses for sale | 4 listings |
| `extract_webpage_text` | Clean readable text, title, word count and HTTP status of public pages | 20 pages |
| `check_website_status` | Uptime and HTTP health with status code, response time, redirects and page title | 20 URLs |
| `search_fsbo_listings` | FSBO.com for-sale-by-owner listings by location or URL with prices, beds, baths and photos | 1 listing |
| `check_vehicle_recalls` | NHTSA vehicle safety recalls, owner complaints, VIN decodes, campaigns or make list | 14 records |
| `expand_short_urls` | Every HTTP redirect hop to the final URL and domain | 20 URLs |
| `get_youtube_channel_videos` | Videos, Shorts or live streams of channels with views, age, duration and subscribers | 5 channels, 14 videos |
| `search_lemmy` | Posts, comments, communities or keyword search results from a public Lemmy instance | 7 records |
| `get_threads_replies` | Public replies under Threads posts with text, author, likes, reply counts, links and media | 5 posts, 14 replies |

## Plans

| Plan | Monthly price | Calls per month |
|---|---|---|
| Free | $0 | 50 |
| Pro | $9 | 548 |
| Business | $29 | 1,768 |

## Limits, sources and terms

- Every tool is read-only and runs one of our own `benthepythondev` Apify Actors on our account. No site login, cookie or source API key is needed on the subscriber side.
- Public pages only. Private, deleted, age or country limited posts and reels return a status row (`private`, `unavailable` or `rate_limited`) with empty lists and null fields. Profile-grid-only fields (plays, isPinned, isPaidPartnership, fromProfile) are not available from a URL lookup.
- The server holds no run state between calls; monitor and only-new options stay on the Apify Actor pages.
- Independent product. Not affiliated with or endorsed by Instagram, Meta, Amazon, TikTok, YouTube, Threads, Flippa, BizQuest, Lemmy, Doing Good Leeds or NHTSA. Use the data lawfully and follow the sources' terms.
