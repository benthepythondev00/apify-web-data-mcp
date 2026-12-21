# Directory submission: SocialBlade Creator Stats -> MCPHubs

Date: 2026-12-21
Store key: `mcphubs-socialblade-creator-stats`
Product: SocialBlade Creator Stats (venture `vnt_370533496e114dbd`)
Job: `job_2a399e1ea0854507` (preparation `job_07ece77bb0504b6d`, api-selling PR #3262)
Submit URL: https://www.mcphubs.ai/submit
Sign-in URL: https://www.mcphubs.ai/sign-in

## Result

- Status: `staged` (blocked before submission; no listing created, no public URL)
- Public buyer URL: none yet
- Fee: $0 (no fee stated on https://www.mcphubs.ai/submit or https://www.mcphubs.ai/terms)
- Account: MCPHubs requires a signed-in account (Google, GitHub or email and password); no account or session exists in the engine and this job may not sign up

## Premise checks (2026-12-21, anonymous)

| Check | Result |
|---|---|
| Product live | https://socialblade-creator-stats.mcpize.run/mcp `initialize` returns 200, serverInfo name "SocialBlade Creator Stats" version 2.14.7; `tools/list` returns 18 tools. https://mcpize.com/mcp/socialblade-creator-stats is 200 and shows Free 50/mo, Pro $9, Business $29 and $0.01 USDC on Base via x402. |
| Website listing URL | https://mcpize.com/mcp/socialblade-creator-stats?utm_source=mcphubs&utm_medium=directory is 200. |
| Repository URL | https://github.com/benthepythondev00/socialblade-creator-stats is 200. |
| Icon | `socialblade-creator-stats/icon.png` is a 512x512 RGBA PNG, 10,088 bytes (form limit 2 MB). |
| Already listed (public) | Zero matches for socialblade, creator stats, influencer, mcpize or benthepythondev in the 3,867 documents of the public MCPHubs `servers` collection (the same collection https://www.mcphubs.ai/servers loads). The 5,606-URL sitemap has 3,863 server detail URLs and zero socialblade entries. |
| Already pending | Zero matches in the 61 documents of the public `pending_servers` collection (all status pending as of 2026-12-21). |
| Search rank before | The `servers` page filters client-side on name and description lowercase substring. Against the 3,867 documents: socialblade 0, creator stats 0, influencer 0, youtube analytics 0, youtube 26, tiktok 1. Our rank is not found of 3,867 for each term. |
| Account/session | No MCPHubs login in `/home/paseo/.secrets` (no web-mcphubs-ai-state.json), no `web_mcphubs_ai` entry in engine `web_sessions`, no mcphubs profile under `~/.secrets/browser-profiles`, and no mcphubs login among the 55 vault entries. |

## Platform rules read

From https://www.mcphubs.ai/terms (last updated 4/18/2025):

- Section 4: "When submitting content to MCPHubs, you must ensure that: You have the right to share the content; The content does not violate any laws or regulations; The content is not misleading or fraudulent; The content does not contain malware or harmful code."
- Section 3: "Provide accurate and truthful information" and "Maintain the security of your account".
- Contact: support@mcphubs.ai.

From https://www.mcphubs.ai/submit and its client bundle:

- Fields: Submission Type (MCP Server or MCP Client), Project Name (required), Short Description (required, max 150 characters), Logo (optional, `image/*`, max 2 MB), Tags (at least one: "Please add at least one tag"), Website URL (optional, `type=url`), Repository URL (optional, `type=url`), Detailed Description (required), Usage Instructions (required), Use Cases (required, one per line).
- Page text: "Submissions are reviewed by our team before being published to the directory. You will be notified via email once your submission is approved."
- Sign-in required: the submit handler checks the Firebase auth user first and otherwise shows "Please sign in to submit a server or client" and routes to `/sign-in`. The sign-in page offers Google, GitHub, or Email and Password, with "Don't have an account? Sign up".
- Writes go to the Firebase `pending_servers` collection with status "pending" and `approvedAt: null`; public `/servers` pages read the approved `servers` collection only, so pending is not public.
- The home page FAQ points to a GitHub issues page for submissions, but https://github.com/mcphubs has no public repositories; the live `/submit` form is the only submission route found.

## Staged form values (from the register and live product facts)

Exact machine-readable values are in `socialblade-creator-stats/mcphubs/kit.json`.

- Submission Type: `MCP Server`
- Project Name: `SocialBlade Creator Stats`
- Short Description (142 chars): `Creator analytics for sponsorship vetting: SocialBlade grade, ranks, 15-day history and 7/30-day gains for YouTube, TikTok, Instagram, Twitch.`
- Logo: `socialblade-creator-stats/icon.png` (512x512 PNG, 10,088 bytes)
- Tags: `socialblade`, `creator analytics`, `influencer vetting`, `youtube`, `tiktok`, `instagram`, `twitch`
- Website URL: `https://mcpize.com/mcp/socialblade-creator-stats?utm_source=mcphubs&utm_medium=directory`
- Repository URL: `https://github.com/benthepythondev00/socialblade-creator-stats`
- Detailed Description: see `kit.json` `longDescription` (2,030 chars): hosted remote Streamable HTTP server, creator tools (`get_creator_stats`, `get_top_creators`, `get_instagram_videos`, `get_snapchat_profile`, `get_snapchat_stories`), 18 read-only tools in total, data coverage limits including Instagram daily history `null`, pricing Free 50/month, Pro $9/1,234, Business $29/3,977 or keyless x402 $0.01 USDC on Base per call, remote endpoint, and comparison with SocialBlade Business API, Modash and HypeAuditor.
- Usage Instructions: see `kit.json` `instructions` (1,071 chars): endpoint, keyless x402 flow, MCPize Bearer key, copy-paste client config, `tools/list`, `get_creator_stats` example, per-call caps and plans.
- Use Cases (one per line, 6 lines): sponsorship vetting; cross-platform creator comparison; suspicious follower spike checks; top creator ranking; Instagram reel video links; creator research across Snapchat, X and Pinterest.

## Blocker

The free MCPHubs form cannot be submitted without a signed-in account and this job may not sign up or change permissions. Ben needs to sign in once at https://www.mcphubs.ai/sign-in (Google, GitHub or email) in the engine's live browser. Once the `web_mcphubs_ai` session is saved, the engine opens https://www.mcphubs.ai/submit, fills the kit values, uploads the icon, presses Submit for Review and records the pending receipt. After the email approval, re-check the exact public page at https://www.mcphubs.ai/servers/<id> anonymously and keep pending review separate from verified public.

## Anonymous read-back after submission (to run later)

- Pending check: read `pending_servers` anonymously (Firestore REST, no cookies) and match `name` = "SocialBlade Creator Stats" and `websiteUrl` containing `mcpize.com/mcp/socialblade-creator-stats`; expect one document with status "pending". Do not call that a public listing.
- Public check after approval: read the `servers` collection without cookies for the same name/website; record the document id and verify `https://www.mcphubs.ai/servers/<id>` returns HTTP 200 with the title "SocialBlade Creator Stats MCP Server" and the staged description.
- Never resubmit while pending or live.
