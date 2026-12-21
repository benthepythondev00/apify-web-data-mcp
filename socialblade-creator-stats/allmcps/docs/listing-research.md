# Listing research: SocialBlade Creator Stats (AllMCPs)

Date: 2026-12-21
Store: AllMCPs

## Search terms
- socialblade: rank before: not found of 30 (browse?q=socialblade returns 30 fuzzy social servers; search_mcp_servers top 10 has no SocialBlade Creator Stats)
- creator analytics: rank before: not found in first 10 returned by search_mcp_servers
- influencer vetting: rank before: not found in first 10 returned by search_mcp_servers
- youtube analytics: rank before: not found in first 10 returned by search_mcp_servers
- tiktok analytics: rank before: not checked live; rival Sociavault MCP leads this intent

## Rivals
- [Sociavault MCP](https://allmcps.com/mcp/sociavault-mcp): Read-only MCP access to public social media data, trends, transcripts, comments, profiles, and ad libraries; STDIO npx install with SOCIAVAULT_API_KEY env; leads with 107 tools across TikTok, Instagram, YouTube, X, LinkedIn and Reddit.
- [CreatorDB](https://allmcps.com/mcp/creatordb): Searches and analyzes YouTube, Instagram, and TikTok creators, content, audiences, niches, sponsorships, and brand activity; STDIO npx install with API key env, 48 tools; leads with creator discovery and sponsor intel.
- [ScrapeAtlas](https://allmcps.com/mcp/scrapeatlas): Access public profiles, posts, videos, comments, and ads from about 40 social platforms through one MCP endpoint; remote Streamable HTTP at api.scrapeatlas.com/mcp with one API key; leads with breadth across about 40 platforms.
- [Sociality.io MCP](https://allmcps.com/mcp/sociality-io-mcp): Query owned and competitor social analytics, posts, and benchmarking data across six major platforms over MCP; remote Streamable HTTP, 8 tools; leads with owned-account analytics and benchmarking.

## Applied
- Title: SocialBlade Creator Stats (the form's Server name; matches the MCPize listing and the GitHub manifest repo name).
- Headline: `Creator analytics for sponsorship vetting: SocialBlade grade, ranks, 15-day history and 7/30-day gains for YouTube, TikTok, Instagram and Twitch.` (148 characters, inside the form's 40-220 card range).
- Description: short description above for the card; the full copy in `socialblade-creator-stats/allmcps/kit.json` names the hosted remote endpoint, the 18 read-only tools, coverage limits (Instagram history null), Free 50 calls/month, Pro $9/1,234 calls, Business $29/3,977 calls and keyless x402 at $0.01 USDC on Base.
- Category: Social Media (exact schema value `🌐 Social Media`), where Sociavault, ScrapeAtlas and Sociality.io sit; Marketing was the alternative in the brief, Social Media is where the opened creator rivals rank.
- Tags: `socialblade`, `creator analytics`, `influencer vetting`, `youtube`, `tiktok` (AllMCPs allows 5).
- Website URL: `https://mcpize.com/mcp/socialblade-creator-stats?utm_source=allmcps&utm_medium=directory`; Repository URL: `https://github.com/benthepythondev00/socialblade-creator-stats`.
- Why: no AllMCPs listing answers the SocialBlade growth-history question; the opened rivals scrape profiles/content or need owned-account OAuth, while this server is a hosted remote endpoint that returns grade, ranks, 15-day history, 7/30/90-day gains and spike dates with no account for x402 calls.

## Feature baseline
- One-click client install config on the listing (Claude Desktop, Cursor, VS Code and more): baseline (4 of 4 rivals); ours: yes, tested by tests/test_allmcps_listing.py (client config in kit.json instructions matches the live endpoint)
- Public repository or website link on the listing: baseline (4 of 4 rivals); ours: yes, tested by tests/test_allmcps_listing.py
- Free entry tier: baseline (4 of 4 rivals state a free tier, free credits or open repo); ours: yes, tested by tests/test_allmcps_listing.py and the keyless HTTP 402 x402 probe in socialblade-creator-stats/lobehub/evidence/live-probe-2026-12-21.txt
- Hosted remote Streamable HTTP endpoint with no local install: differentiator (2 of 4 rivals, ScrapeAtlas and Sociality.io, are remote; Sociavault and CreatorDB are STDIO npx); ours: yes
- Cross-platform creator growth history with SocialBlade grade, ranks, 7/30/90-day gains and spike dates: differentiator (0 of 4 rivals); ours: yes, tested by tests/test_allmcps_listing.py against the live tools/list names
- Keyless pay-per-call via x402 with no account or API key: differentiator (4 of 4 rivals need an API key env var or account sign-in on their AllMCPs pages); ours: yes
- Verified working badge from a completed MCP handshake: baseline handled by AllMCPs after submission (all 4 rivals show it); ours: missing until AllMCPs runs its check after approval, recorded in Rank after live

## AI search (GEO/AEO)
- What MCP server checks SocialBlade creator stats for YouTube, TikTok, Instagram and Twitch? answered by the short description and the MCPize listing page https://mcpize.com/mcp/socialblade-creator-stats
- How much does SocialBlade Creator Stats cost? answered by the pricing notes in kit.json (Free 50/month, Pro $9/1,234, Business $29/3,977, or $0.01 USDC per call via x402)
- Can an AI agent use it without an API key or account? answered by the keyless x402 line in the instructions and README.md
- Does it return Instagram daily history? answered by the data coverage paragraph in the long description (Instagram history returns null)
- How is it different from ScrapeAtlas, Sociavault or CreatorDB? answered by the comparison paragraph in the long description: growth history, grade, ranks and spike dates instead of profile scraping or audience demographics

## Rank after live
(day 7 and day 30 reads are appended here by the engine)
