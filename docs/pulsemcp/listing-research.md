# Listing research: PulseMCP Web-Data MCP Servers (PulseMCP)

Date: 2026-12-08
Store: PulseMCP

## Search terms
- `ad library mcp`: rank before: not found (0 results on `site:pulsemcp.com/servers` for `benthepythondev00` / `ad-library-intelligence` on 2026-11-23 and 2026-12-08)
- `socialblade mcp`: rank before: not found (0 results on `site:pulsemcp.com/servers` for `socialblade-creator-stats`)
- `reddit mcp`: rank before: not found (0 results on `site:pulsemcp.com/servers` for `reddit-posts-search-comments`)
- `real estate mcp`: rank before: not found (0 results on `site:pulsemcp.com/servers` for `listingrail`)

## Rivals
- [Firecrawl MCP](https://github.com/firecrawl/firecrawl-mcp-server): General web scraping and crawling MCP server; credit-based plans ($16-$83+/mo); leads with markdown scraping and crawling. Verified user complaints: runaway crawls and credit burn without policy enforcement (issue #211), missing cost and safety info in hosted tool descriptions (issue #525).
- [Bright Data MCP](https://github.com/brightdata/brightdata-mcp): General proxy and web data MCP server; Free 5,000 requests/mo, then $1.50/1k results ($8/GB); leads with unblocked web access. Verified user complaints: excessive token consumption from unfiltered responses (issue #40), intermittent 502 Bad Gateway errors with no retry guidance (issue #104).
- [Apify MCP](https://github.com/apify/apify-mcp-server): Dynamic MCP gateway over the Apify Store; Apify usage + actor fees ($5/mo free tier); leads with access to thousands of actors. Verified user complaints: OpenAI invalid tool schemas where arrays omit `items` and tool names contain double-dash `--` (issue #36).

## Applied
- Title: Name each PulseMCP submission by the job rather than a brand: `Ad Library Intelligence MCP: Meta, Google & LinkedIn Ads`, `SocialBlade Creator Stats MCP: YouTube, TikTok & Instagram`, `Reddit Data MCP: Comment Trees & Date-Range Search`, and `Listingrail Property Listings MCP: 24 Portals in 13 Countries`.
- Headline: Lead each server folder `README.md` with a 40-60 word direct definition stating exact tool count, platforms covered, per-call pricing and free tier, hard item caps, and zero scraping setup.
- Description: Include a tool/cap table, one verified compact JSON output sample from live `tools/call`, a factual comparison line against Firecrawl and Apify MCP, 3 two-sentence GEO FAQ answers, and `?utm_source=pulsemcp&utm_medium=directory` on every outbound MCPize, Apify, and Listingrail link.
- Why: PulseMCP pulls listing copy from the submitted GitHub repo and allows search and AI-search crawlers (`Googlebot`, `OAI-SearchBot`, `Claude-SearchBot`, `PerplexityBot`) while blocking model-training bots. Addressing the top four GitHub complaints on Firecrawl, Bright Data, and Apify MCP differentiates our narrow JSON endpoints and makes the 30-day 5-visit referral test measurable via UTM tags.

## Feature baseline
- Strict OpenAI/Claude/Cursor tool-schema validation (no arrays missing `items`, no `--` tool names, non-empty descriptions): baseline (required by all 3 major MCP clients; Apify MCP issue #36); ours: yes, tested by `tests/test_pulsemcp_precheck.py` and `tests/contract/test_pulsemcp_servers.py`.
- Explicit per-call price, free monthly tier, and enforced max-items cap in every tool description: differentiator (fixes Firecrawl issues #211 and #525); ours: yes, tested by `scripts/pulsemcp_precheck.py::validate_tool_cost_and_caps`.
- Compact default output with `fields` / `limit` / `include_details` controls: differentiator (fixes Bright Data issue #40); ours: yes, tested by `scripts/pulsemcp_precheck.py::compact_rows` and live `tools/list` checks.
- Live health gate within 24h of submission and structured retry-after error guidance (plus upstream 401/402/403 redaction): differentiator (fixes Bright Data issue #104); ours: yes, tested by `scripts/pulsemcp_precheck.py::format_retry_after_error` and `run_live_precheck`.
- Structured GitHub README with 40-60 word top definition, JSON sample, 3 two-sentence GEO FAQs, Firecrawl/Apify comparison, and UTM-tagged outbound links: baseline for PulseMCP ingestion + GEO citability; ours: yes, tested by `tests/test_pulsemcp_precheck.py`.

## AI search (GEO/AEO)
- "How do I pull Meta and Google Ad Library ads in Claude or Cursor?": answered by the top 55-word definition and FAQ #1 in `ad-library-intelligence/README.md`.
- "How do I pull SocialBlade creator stats in Claude or Cursor?": answered by the top 53-word definition and FAQ #1 in `socialblade-creator-stats/README.md`.
- "How do I pull Reddit comment trees and date-range archives in Claude or Cursor?": answered by the top 56-word definition and FAQ #1 in `reddit-posts-search-comments/README.md`.
- "How do I query live Zillow, Rightmove, and Idealista listings in Claude or Cursor?": answered by the top 54-word definition and FAQ #1 in `listingrail/README.md`.
- "How much does a call cost?" and "How is this different from Firecrawl or Apify MCP?": answered in 2-sentence FAQ blocks across all four server READMEs.

## Rank after live
(day 7 and day 30 reads are appended here by the engine)
