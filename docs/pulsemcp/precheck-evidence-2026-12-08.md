# PulseMCP Pre-Submission Evidence (2026-12-08)

## 1. Auto-indexing & Cloudflare access check
- Google `site:pulsemcp.com/servers` for `ad-library-intelligence`, `socialblade-creator-stats`, `listingrail`, `reddit-archive-history`: 0 indexed results on 2026-12-08.
- Google `site:pulsemcp.com` for `mcpize` or `benthepythondev`: 0 indexed results on 2026-12-08.
- Official MCP Registry (`https://registry.modelcontextprotocol.io/v0/servers?search=benthepythondev00`): HTTP 200, 30 versioned server records live on 2026-12-08.
- Direct HTTP check on `https://www.pulsemcp.com/submit` and `https://www.pulsemcp.com/servers?query=benthepythondev00`:
  - OVH VPS `curl`: HTTP 403 (`Attention Required! | Cloudflare`)
  - Residential `macrender` `curl`: HTTP 403 (`Attention Required! | Cloudflare`)
  - Headless Chromium (Playwright): HTTP 403 (`Access Denied We offer API-based access to our data. Please contact hello@pulsemcp.com for more details.`)
  - Per red line ("Never bypass Cloudflare CAPTCHAs or anti-bot challenges; if Turnstile blocks submission, raise a step for Ben"), no bypass was attempted; Ben submits the 4 live GitHub URLs from his desktop browser once this PR is merged to `main`.

## 2. Live health gate & strict tool-schema check (2026-12-08)
All 4 flagship hosted MCP servers passed strict OpenAI/Claude/Cursor `tools/list` validation (0 schema errors), cost/cap description checks, and a real live `tools/call` returning HTTP 200 and `isError: false`:

| Server | Endpoint | Tools | Schema errors | Live `tools/call` | Status |
|---|---|---:|---:|---|---|
| `ad-library-intelligence` | `https://ad-library-intelligence.mcpize.run/mcp` | 8 | 0 | `get_ads_txt(["nytimes.com"], limit=3)` | HTTP 200 (`isError=false`, 5.78s) |
| `socialblade-creator-stats` | `https://socialblade-creator-stats.mcpize.run/mcp` | 5 | 0 | `get_creator_stats(["@mkbhd"])` | HTTP 200 (`isError=false`, 7.23s) |
| `reddit-posts-search-comments` | `https://reddit-posts-search-comments.mcpize.run/mcp` | 9 | 0 | `get_subreddit_posts(["python"], max_posts_per_subreddit=3)` | HTTP 200 (`isError=false`) |
| `listingrail` | `https://listingrail.com/mcp` | 3 | 0 | `list_sources()` | HTTP 200 (`isError=false`, 0.34s) |

## 3. 30-day referral test baseline
- Start date: 2026-12-08 (upon PulseMCP submission)
- Evaluation date: 2027-01-07 (30 days)
- Pass threshold: >= 5 referral visits (`utm_source=pulsemcp&utm_medium=directory` or `pulsemcp.com` referrer)
- Baseline before submission: 0 listings on `pulsemcp.com/servers`, 0 referral visits
