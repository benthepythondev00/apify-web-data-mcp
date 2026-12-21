# Listing research: SocialBlade Creator Stats (mcp.directory)

Date: 2026-12-21
Store: MCP.Directory (https://mcp.directory)

## Search terms

Checked anonymously on 2026-12-21. Homepage search `https://mcp.directory/?q=socialblade` contained no match (0 hits for "socialblade" in the returned page); direct server URLs for this product answered 404.

- socialblade: rank before: not found
- creator stats: rank before: not found (no matching listing page)
- youtube analytics: rank before: not found (YouTube rivals listed, this product absent)
- tiktok analytics: rank before: not found
- subscriber count growth: rank before: not found

## Rivals

Opened on MCP.Directory on 2026-12-21:

- [YouTube Data API](https://mcp.directory/servers/youtube-data-api): "Connects to YouTube Data API v3 to search videos, get channel stats, analyze trending content, and extract transcripts."; free local stdio server, requires your own YouTube Data API v3 key and quota; leads with token-lean video/channel stats and transcripts; no SocialBlade history, grades or cross-platform gains.
- [YouTube Data](https://mcp.directory/servers/youtube-data): "Connects to YouTube's API to fetch video details, transcripts, channel stats, and trending content."; free local stdio server, requires `YOUTUBE_API_KEY`; leads with multi-language transcripts and engagement ratios; YouTube only, no TikTok/Instagram/Twitch history.
- [rolli-mcp](https://mcp.directory/servers/rolli-mcp): "Social media search and analytics MCP server for X, Reddit, YouTube, Facebook, Instagram, Threads, Bluesky with keyword and user profile analysis."; MIT local server, requires a Rolli account API token; leads with keyword/user searches; no SocialBlade grade, ranks or 7/30/90-day gain history.
- [Metricool](https://mcp.directory/servers/metricool): "Retrieves social media analytics and schedules posts across Instagram, Facebook, Twitter, LinkedIn, TikTok, and YouTube through the Metricool platform."; official server, requires a Metricool Advanced Tier account; leads with own-brand metrics and scheduling; no public-creator SocialBlade history for arbitrary profiles.

## Applied

- Title: SocialBlade Creator Stats (auto-pulled from the GitHub repo by MCP.Directory)
- Headline (Short Description, 82 chars): SocialBlade creator stats: YouTube, TikTok, Instagram & Twitch gains. $0.01 x402
- Description: auto-pulled from https://github.com/benthepythondev00/socialblade-creator-stats ("Subscriber and follower history, 7/30/90-day gains and spike dates for YouTube, TikTok, Instagram and Twitch creators. Hosted MCP server, bring your MCPize key.")
- Why: no MCP.Directory listing returned SocialBlade history or grades. Rivals need a local install plus a YouTube/Rolli/Metricool account key and cover current content or own-brand analytics. Ours is a hosted remote server: one call returns grade, ranks, 15-day daily history and 7/30/90-day gains for up to 10 profiles across four platforms, keyless at $0.01 x402 or Free 50/mo.

## Feature baseline

- MCP tool definitions with install configs: baseline (4 of 4 rivals); ours: yes, MCP.Directory auto-generates configs on publish
- Public creator/social lookups without source login: baseline (4 of 4 rivals return public or account social data); ours: yes, public pages only, no login
- Free entry point: baseline (rivals free local servers; Metricool needs paid tier); ours: yes, Free 50 calls/mo and $0.01 x402 per call
- Hosted remote MCP, no local install or own API quota: differentiator (0 of 4 rivals are hosted keyless-style; all need local install or account key); ours: yes, tested by live `initialize` probe in ../evidence/live-probe-2026-12-21.txt
- Cross-platform SocialBlade history, gains and spike dates in one call: differentiator (0 of 4 rivals); ours: yes (`get_creator_stats`, `get_top_creators`)

## AI search (GEO/AEO)

- "Which MCP server gives SocialBlade stats for YouTube, TikTok, Instagram and Twitch?": answered by the submitted Short Description and the GitHub repo description ("7/30/90-day gains and spike dates").
- "How much does SocialBlade Creator Stats cost?": answered by the Short Description ($0.01 x402 per call; Free 50/mo on MCPize).
- "Does it need a local install or a YouTube API key?": answered by the repo README (hosted MCPize endpoint, bring your MCPize key, no source login).

## Rank after live

(day 7 and day 30 reads are appended here by the engine)
