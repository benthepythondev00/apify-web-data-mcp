# Listing research: SocialBlade Creator Stats (lobehub)

Date: 2026-12-21
Store: LobeHub MCP Marketplace (https://lobehub.com/mcp)

## Search terms

Checked with the keyless LobeHub Marketplace MCP API (`https://lobehub.com/api/mcp`, `lobehub_search_marketplace`, kind `mcp`) on 2026-12-21. The public plugin API returned HTTP 404 for `benthepythondev00-socialblade-creator-stats`, so the product ranked before on none of these terms. Totals of 500 are the API's search result cap.

- socialblade: rank before: not found of 0
- creator stats: rank before: not found of 500
- youtube analytics: rank before: not found of 500
- tiktok analytics: rank before: not found of 500
- influencer vetting: rank before: not found of 84
- subscriber count: rank before: not found of 358

## Rivals

Opened on LobeHub and read through its public plugin API on 2026-12-21 (canonical pages are `https://lobehub.com/mcp/<identifier>`):

- [Audiense Insights MCP Server](https://lobehub.com/mcp/audienseco-mcp-audiense-insights): "MCP server for Claude that provides marketing insights and audience analysis from Audiense reports, covering demographic, cultural, influencer, and content engagement analysis."; free local npx server, requires an Audiense account and `AUDIENSE_CLIENT_ID` / `AUDIENSE_CLIENT_SECRET`; 213 installs, 0 ratings, 8 tools; leads with Audiense report audience and influencer analysis; its README says "This repository is no longer maintained."
- [YouTube MCP Server](https://lobehub.com/mcp/zubeidhendricks-youtube-mcp-server): "A Model Context Protocol (MCP) server implementation for YouTube"; free local npm server, requires `YOUTUBE_API_KEY`; 199 installs, 0 ratings, 10 tools, unvalidated; leads with YouTube video, channel and transcript tools through the YouTube Data API; open issue #32 reports 8 MCP spec conformance violations and issue #35 says the Smithery install link stops working Oct 31.
- [TikTok MCP](https://lobehub.com/mcp/seym0n-tiktok-mcp): TikTok access through TikNeuron for video subtitles, virality analysis and video chat; free local node server, requires a TikNeuron account and `TIKNEURON_MCP_API_KEY`; 167 installs, 0 ratings, unvalidated; leads with TikTok video analysis only; its install instructions use `node path\build\index.js` and issue #1 reports the Glama listing is missing a Dockerfile.
- [EveryInfra: TikTok, Instagram, Amazon & SERP Data](https://lobehub.com/mcp/everyinfra): "Structured data from TikTok, Instagram, X, YouTube, LinkedIn, Reddit, Amazon and Google search via one API key."; hosted remote HTTP server with 25 tools, requires `EVERYINFRA_API_KEY`; data collection from $0.56 per 1,000 requests and search from $0.69 to $2.78 per 1,000 requests; 89 installs, 0 ratings; leads with broad scraping and search through one key.
- [Instagram MCP Server](https://lobehub.com/mcp/hasdata-instagram-mcp): "Public Instagram profiles, posts, reels, comments, popular Reels, trends and locations as JSON."; hosted and local hybrid with 7 tools, requires `HASDATA_API_KEY`; Free tier 100 tool calls per month, Startup $49/mo, Basic $99/mo; 54 installs, 0 ratings; leads with Instagram-only public data.

## Applied

- Title: SocialBlade Creator Stats: Influencer Vetting & Creator Analytics (identifier `benthepythondev00-socialblade-creator-stats`, version 2.14.7)
- Headline: Creator analytics and content research in 18 read-only tools: SocialBlade grade, ranks, 15-day history, 7/30/90-day gains and spike dates for YouTube, TikTok, Instagram and Twitch, plus Snapchat, X, Pinterest and content sources. Hosted remote MCP on MCPize: Free 50 calls/mo, Pro $9/mo, Business $29/mo or $0.01 x402 per call.
- Description: the manifest and `package.json` carry that copy, the 9 tags, category `social`, icon `https://raw.githubusercontent.com/benthepythondev00/apify-web-data-mcp/main/socialblade-creator-stats/icon.png`, homepage `https://mcpize.com/mcp/socialblade-creator-stats`, and cloud endpoint `https://socialblade-creator-stats.mcpize.run/mcp`. All 18 tool schemas are read from the live server.
- Why: the `socialblade` search has 0 listings and the closest creator-analysis listings on LobeHub either require a local install plus an external API key or account (Audiense, YouTube MCP Server, TikTok MCP, EveryInfra, HasData) or cover only one platform. Our hosted remote server returns cross-platform SocialBlade growth history, gains and spike dates in one call, supports keyless $0.01 x402 pay-per-call beside Free 50/mo and $9/mo plans, and needs no source login or local install. The listing leads with the influencer-vetting job and the exact tools, then states the price and limits.

## Feature baseline

Read on the five rival LobeHub pages, their repositories and the live endpoint on 2026-12-21. Baseline means all or most of the five rivals have it.

- MCP tool definitions with JSON input schemas: baseline (5 of 5 rivals publish tool or server metadata); ours: yes, tested by `tests/test_socialblade_lobehub_manifest.py::test_manifest_tools_match_canonical_server`
- Public creator or social data lookups: baseline (5 of 5 rivals return public social or creator data); ours: yes, tested by `tests/test_socialblade_lobehub_manifest.py::test_manifest_tools_match_canonical_server` and `evidence/live-probe-2026-12-21.txt`
- Free entry point before paying: baseline (4 of 5 rivals offer a free local server or a free tier; EveryInfra charges from $0.56 per 1,000 requests); ours: yes, tested by `tests/test_socialblade_lobehub_manifest.py::test_live_facts_and_pricing` (Free 50 calls/mo and keyless x402)
- Hosted remote MCP with no local install: differentiator (2 of 5 rivals list a remote HTTP option: EveryInfra and HasData; Audiense, YouTube MCP Server and TikTok MCP require local npm/Node installs); ours: yes, tested by anonymous initialize and tools/list in `evidence/live-probe-2026-12-21.txt`
- Cross-platform creator history, 7/30/90-day gains and spike dates in one call: differentiator (0 of 5 rivals return SocialBlade history or spike dates; Audiense returns Audiense reports, YouTube and TikTok tools return current platform content); ours: yes, tested by `tests/test_socialblade_lobehub_manifest.py::test_manifest_tools_match_canonical_server`
- Keyless x402 pay-per-call at $0.01 USDC on Base beside monthly plans: differentiator (0 of 5 rivals list x402 pay-per-call); ours: yes, tested by `tests/test_socialblade_lobehub_manifest.py::test_live_facts_and_pricing` and the HTTP 402 probe in `evidence/live-probe-2026-12-21.txt`
- Compact default output with `fields` selection and `limit` caps: differentiator (0 of 5 rival listings describe field selection or item caps on their pages); ours: yes, tested by `tests/test_socialblade_lobehub_manifest.py::test_manifest_tools_match_canonical_server`

## AI search (GEO/AEO)

- "How can an AI agent pull SocialBlade creator stats without an API key?": answered by the listing description and README FAQ 1 (keyless call returns an HTTP 402 x402 challenge for $0.01 USDC on Base).
- "How much does SocialBlade Creator Stats cost on LobeHub?": answered by the listing description and README Pricing (Free 50 calls/mo, Pro $9/mo, Business $29/mo, or $0.01 USDC on Base per x402 call).
- "What does get_creator_stats return for vetting an influencer?": answered by the `get_creator_stats` tool description in `lhm.plugin.json` and README FAQ 3 (compact 12-field default, `fields: ["all"]` for grade, ranks, totals and daily history).
- "Is there a creator analytics MCP server for YouTube, TikTok, Instagram and Twitch?": answered by the listing title and description and the `get_creator_stats` tool schema (1 to 10 profiles per call across those platforms).
- "Does this need a local install or a SocialBlade login?": answered by the README Connect section and Data attribution (hosted Streamable HTTP endpoint, no local install, public pages only, no source login or cookies).

## Rank after live

(day 7 and day 30 reads are appended here by the engine)
