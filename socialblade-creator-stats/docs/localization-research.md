# Localization research: SocialBlade Creator Stats (MCPize + GitHub landing)

Date: 2026-12-19
Store: MCPize (canonical listing) and GitHub Markdown landing pages

## Canonical source checked first

- Live MCPize server record `800da252-caf8-4dff-ad05-5ea9848a2e7b` read on 2026-12-19 (updated_at `2026-12-19T15:43:03.153461+00:00`): `SocialBlade Creator Stats: Influencer Vetting & Creator Analytics`, 18 tools, Free 50 calls/month, Pro $9/1,111 calls, Business $29/3,580 calls, keyless x402 at $0.01 USDC on Base.
- Repo `socialblade-creator-stats/server.json` matches those facts: 18 tools, Free 50/mo, Pro $9/1,111, Business $29/3,580, x402 $0.01 USDC on Base, Authorization optional.
- Repo `socialblade-creator-stats/mcpize-listing.json` is older (5 SocialBlade tools, Free 100/mo) and is owned by open PR #13 (needs-ben), so it was not edited here. The localization pack validates against `socialblade-creator-stats/i18n/manifest.json`, whose facts are cross-checked against `server.json` in `tests/test_socialblade_i18n.py`.
- MCPize's `servers` table has no per-locale columns (`name`, `seo_title`, `seo_description`, `description`, `long_description`, `tags` only), so localized store payloads are staged in `socialblade-creator-stats/i18n/mcpize-listing.<locale>.json` and served as localized Markdown landing pages, LLM summaries and JSON-LD in this repo.

## Search terms

MCPize search ranks read on 2026-12-19 (marketplace query, page 1):
- `socialblade`: rank before: #1 of 1
- `creator stats`: rank before: #1 of 1
- `influencer`: rank before: #1 of 2
- `influencer vetting`: rank before: #1 of 1
- `creator analytics`: rank before: #1 of 1
- `x402`: rank before: #22 of 24 (page 1)
- `usdc`: rank before: #20 of 24 (page 1)
- `pay per call`: rank before: not found of 5

Non-English terms on MCPize (English-indexed store; no localized metadata fields):
- `youtube statistiken` (de): rank before: not found of 0
- `estadisticas de creadores` (es): rank before: not found of 0
- `statistiques createur` (fr): rank before: not found of 0
- `estatisticas de criadores` (pt-BR): rank before: not found of 0
- `クリエイター 統計` (ja): rank before: not found of 0
- `크리에이터 통계` (ko): rank before: not found of 0

## Rivals

Live MCPize listing pages opened on 2026-12-19:
- [YouTube Research](https://mcpize.com/mcp/youtube-research): "Turn hours of YouTube research into seconds. 14 tools: multi-query search, windowed transcripts, 30-video batch metadata, 500-comment mining"; $19/mo for 10,000 calls and a Free 500-call tier, 5 MCPize subscribers, 5.0 from 1 review; leads with speed and tool count, YouTube-only.
- [Social Scrapers](https://mcpize.com/mcp/social-scrapers): "Read public Instagram, YouTube and TikTok data live"; Starter $19/mo, 1 MCPize subscriber, no MCPize reviews yet; leads with public profile, post, reel, comment and transcript data across three platforms.
- [Instagram Profile Data API](https://mcpize.com/mcp/instagram-profile-data-api): "Public Instagram profile data for AI agents"; Free 50 calls/mo and Pro $7/mo for 1,000 calls, 1 MCPize subscriber, no reviews yet; leads with Instagram-only profile fields and x402 tool pricing at $0.01.
- [Instagram Profile API](https://mcpize.com/mcp/instagram-profile-api): "Public Instagram profile data: exact followers, following, posts count, bio and links"; 4 tools, Free tier and Pro $9/mo, 1 MCPize subscriber, no reviews yet; leads with exact follower and engagement data, Instagram-only.
- [x-trend-intelligence-mcp](https://mcpize.com/mcp/x-trend-intelligence-mcp): "8 social intelligence tools for X/Twitter"; Starter $29/mo, 0 MCPize subscribers, no reviews yet; leads with sentiment and brand monitoring, X-only.
- [YouTube Channel Intelligence](https://mcpize.com/mcp/youtube-channel-intelligence): "24 tools for YouTube research, SEO, competitor spying, monetization, script analysis"; Free tier and Pro $9/mo, 3 MCPize subscribers; leads with channel strategy inside Claude, YouTube-only.

## Applied

- Title: Localized title keeps the brand `SocialBlade Creator Stats` and translates the influencer vetting and creator analytics promise for each locale (for example `SocialBlade Creator Stats: Influencer-Prüfung & Creator-Analysen` in German).
- Headline: Every localized landing page leads with the sponsorship vetting job, the 18 read-only MCP tools and the keyless x402 price ($0.01 USDC on Base) beside the Free 50/mo and Pro $9 plans.
- Description: The store listing payload keeps the same field names as `mcpize-listing.json` (`name`, `seo_title`, `seo_description`, `description`, `long_description`, `tags`) and carries the same numeric facts, tool names, caps, sample JSON, pricing table, competitor comparison and five FAQ answers in each locale.
- Tags: Every locale carries the shared technical tags (`socialblade`, `youtube`, `tiktok`, `instagram`, `twitch`, `x402`, `usdc`, `base`, `mcp`, `pay-per-call`, `creator analytics`) plus four localized terms for local search pages.
- Attribution: Every landing page and LLM summary links to the live MCPize listing (`https://mcpize.com/mcp/socialblade-creator-stats`), the endpoint, the repository and the existing English landing page; the store listing payload links only MCPize-native pages and the Glama connector, with no external checkout or rival marketplace links.
- Why: MCPize has no localized listing columns yet, so these staged payloads and public GitHub landing pages multiply the indexable surface in de, es, fr, pt-BR, ja and ko without overwriting the English listing that already ranks #1 on `socialblade`, `creator stats`, `influencer`, `influencer vetting` and `creator analytics`.

## Feature baseline

- Keyless x402 HTTP 402 payment challenge on Base USDC: baseline (3 of 6 rivals list x402 per-call tools); ours: yes, tested by `tests/contract/test_socialblade_mcp.py::test_keyless_tools_call_returns_http_402_base_usdc_challenge`.
- Remote Streamable HTTP MCP endpoint with strict tool schemas: baseline (6 of 6 rivals); ours: yes, tested by `tests/contract/test_socialblade_mcp.py::test_keyless_tools_list_passes_strict_schema_validation`.
- Free tier beside paid plans: baseline (5 of 6 rivals); ours: yes, facts cross-checked in `tests/test_socialblade_i18n.py::test_facts_match_repo_canonical_metadata`.
- Explicit per-call price and item cap in listing and metadata: baseline (4 of 6 rivals list prices and quotas); ours: yes, tested by `tests/test_socialblade_i18n.py::test_every_locale_lists_all_tools_and_prices`.
- Six-language localized metadata, landing copy, LLM summary and JSON-LD: differentiator (0 of 6 rivals publish localized MCPize metadata or landing pages); ours: yes, tested by `tests/test_socialblade_i18n.py`.
- Compact default record with structured per-creator status (`ok`, `not_tracked`, `blocked`, `bad_link`): differentiator (0 of 6 rival listings mention row-level status); ours: yes, carried in every locale and documented in `socialblade-creator-stats/evidence/field-coverage-2026-11-01.txt`.

## AI search (GEO/AEO)

- "How can an AI agent pull SocialBlade creator stats without an API key?": answered by FAQ 1 and the top summary in `socialblade-creator-stats/i18n/README.<locale>.md`, `llms.<locale>.txt`, and the localized store listing.
- "How much does each x402 tool call cost?": answered by FAQ 2 and the pricing block ($0.01 USDC on Base across all 18 tools, up to 10 profiles, queries or links, 50 records or 100 ranked creators per call).
- "How does SocialBlade Creator Stats compare with the SocialBlade Business API or HypeAuditor?": answered by FAQ 3 and the comparison section naming YouTube Research, Social Scrapers, Instagram Profile Data API and x-trend-intelligence-mcp with their live prices.
- "What happens if a creator is untracked or Instagram history is requested?": answered by FAQ 4 (structured status plus `not_tracked`/`blocked`/`bad_link`; Instagram history returns `null` without SocialBlade login).
- "Which non-SocialBlade sources are covered and what are their limits?": answered by FAQ 5 and the tool list covering Snapchat, X, Pinterest, dev.to, Europeana, Met, NASA, PeerTube and MangaDex with hard caps.
- "Wo kann ich SocialBlade-Creator-Daten ohne API-Schlüssel abrufen?": answered by the German landing page and `llms.de.txt` fact 1 with the endpoint and $0.01 USDC price.
- "¿Cómo obtengo estadísticas de creadores de SocialBlade para un agente de IA?": answered by the Spanish FAQ 1 and `llms.es.txt`.
- "クリエイター統計を取得できる MCP サーバーは？": answered by the Japanese landing page summary and `llms.ja.txt` facts.

## Rank after live

(day 7 and day 30 reads are appended here by the engine)
