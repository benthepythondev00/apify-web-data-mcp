# Directory submission: SocialBlade Creator Stats -> mcp.tc

Date: 2026-12-21
Store key: `mcp-tc-socialblade-creator-stats`
Product: SocialBlade Creator Stats (venture `vnt_370533496e114dbd`)
Job: `job_ee68cade73c34ca8` (preparation `job_07ece77bb0504b6d`, api-selling PR #3262)
Submit URL: https://mcp.tc/submit

## Result

- Status: `staged` (kit ready; submission happens only after the ship slot, then verified by anonymous read-back)
- Public buyer URL: none yet (expected form https://mcp.tc/i/<slug>, slug assigned by mcp.tc on submission)
- Fee: $0 (submit page: "No account needed", "One listing per server")
- Account: none needed for submission or for keyless x402 calls

## Premise checks (2026-12-21, anonymous)

| Check | Result |
|---|---|
| Product live | POST initialize to https://socialblade-creator-stats.mcpize.run/mcp returned HTTP 200, serverInfo name "SocialBlade Creator Stats" version 2.14.7; tools/list returned 18 tools. Keyless tools/call get_creator_stats returned HTTP 402 with an x402 Base USDC challenge maxAmountRequired 10000 ($0.01). No payment was made. |
| Already listed (public) | https://mcp.tc/directory?q=socialblade returned HTTP 200 with "Showing 0 of 2,657" and "No servers match". q=creator stats returned 1 unrelated result (FCHQ). q=influencer returned 5 results, q=youtube returned 29 results, none is this server. https://mcp.tc/i/socialblade-creator-stats and https://mcp.tc/i/mcp-tc-socialblade-creator-stats both returned HTTP 404. |
| Submit form | https://mcp.tc/submit HTTP 200. Fields: url (required, Server URL), note (optional, maxlength 500), notify (optional email), website (hidden honeypot), t (hidden token). Page text: "No account needed", "usually within minutes, or after a person's review", "One listing per server. If it's already here, you go straight to its page." |
| Icon | socialblade-creator-stats/icon.png is a 512x512 RGBA PNG, 10,088 bytes (not required by the mcp.tc form; mcp.tc reads the server card and tools). |
| preparation PR | https://github.com/benthepythondev00/api-selling/pull/3262 is closed (docs(marketing): research untested marketplaces for SocialBlade Creator Stats). |

## Platform rules read

From https://mcp.tc/submit :

- "We list Public MCP servers: a hosted endpoint over https, or a package anyone can install. One listing per server."
- "No malware, phishing, credential harvesting, illegal content, or names that pose as someone else's product."
- "Don't include personal data in the note: the URL and the note are checked automatically, including by an AI model. We keep them for up to 12 months"

From https://mcp.tc/terms (read 2026-12-21):

- "You may only submit public MCP servers: a hosted endpoint, a public repository or a package anyone can install. Don't submit, and we won't list: malware, phishing or anything built to collect credentials or personal data by deception; servers that pose as another company's product or misuse its trademarks; illegal content, or servers that exist mainly to spread it; spam, duplicates or things that aren't MCP servers."
- "A program connects to the submitted address and runs the MCP handshake, lists the tools, detects how sign-in works, and reads the server card, the official MCP Registry entry and the repository or package page when they exist."
- "A listing goes live automatically only when ... the server's name doesn't claim a brand it doesn't belong to; we can tell who makes the server: its domain or the maker's own repository is well known, or independent public sources name the maker; the listing has a name and a description ... a hosted server answered our check over Streamable HTTP and its sign-in method is known"
- "Listed remote servers are checked again every day. Every 3 hours we also read the tool lists that servers show without sign-in"

No UI was created or changed for this job (directory listing submission only), so the frontend-design and competitor-screenshot UI process does not apply; the rival listings above were read on mcp.tc itself.

## Staged form values

Exact machine-readable values are in `socialblade-creator-stats/mpctc/kit.json`.

- Server URL: `https://socialblade-creator-stats.mcpize.run/mcp`
- Note (467 of 500 chars): `SocialBlade Creator Stats: hosted remote MCP server for creator analytics. Tools get_creator_stats (SocialBlade grade, ranks, 15-day history, 7/30-day gains, spike dates for YouTube, TikTok, Instagram, Twitch, up to 10 profiles/call) and get_top_creators (top lists, up to 100/call), plus 16 more read-only research tools. Free 50 calls/month, Pro $9/month, Business $29/month, or keyless x402 $0.01 USDC on Base per call. No account needed to connect for x402 calls.`
- Email me when listed: leave empty (no address given for this directory; the status page updates by itself)

## Submit and verify (after the ship slot)

1. Fetch https://mcp.tc/submit fresh (the hidden `t` token rotates), then POST the form with url, note, empty website honeypot and the fresh t value. Do not resubmit if the response or a later directory read shows the server already listed or pending.
2. Record the status page URL from the response as the submission receipt (pending review, not public).
3. Anonymous read-back: `curl -sS -o /dev/null -w '%{http_code}' https://mcp.tc/directory?q=socialblade` and `curl -sS https://mcp.tc/i/<slug>` for the slug on the status page. Keep staged, submitted, pending_review and verified_public separate.
4. Record referral (utm_source=mcp-tc on the MCPize websiteUrl in kit.json), first useful use and paid use separately once the listing is public.

## Blocker

None for submission: no account, no fee, no login, no spend. The only gate left is the engine ship slot for this new listing.
