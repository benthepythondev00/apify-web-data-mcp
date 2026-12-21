# AllMCPs submission kit: SocialBlade Creator Stats

Store: AllMCPs (https://allmcps.com)
Product: SocialBlade Creator Stats
Store key: `allmcps-socialblade-creator-stats`
Status: staged (not submitted, not pending review, not verified public)
Submit page: https://allmcps.com/submit
Agent submit endpoint: https://allmcps.com/api/mcp (tool `submit_mcp_server`)
MCPize listing: https://mcpize.com/mcp/socialblade-creator-stats
Manifest repository: https://github.com/benthepythondev00/socialblade-creator-stats
MCP endpoint: https://socialblade-creator-stats.mcpize.run/mcp

## Copy (from kit.json)

- Name: SocialBlade Creator Stats
- Repository or website URL (the `url` field): https://github.com/benthepythondev00/socialblade-creator-stats
- Category: 🌐 Social Media (exact enum value from `submit_mcp_server`; form label "Social Media")
- Short description (148 characters, inside the form's 40-220 card range): Creator analytics for sponsorship vetting: SocialBlade grade, ranks, 15-day history and 7/30/90-day gains for YouTube, TikTok, Instagram and Twitch.
- Contact email: required. The approval email with the claim link goes to this address. Not on file anywhere the engine holds, so the ship step asks Ben for the exact inbox (needs_ben card, copy row prefilled from kit.json). Never guess it.
- Website: https://mcpize.com/mcp/socialblade-creator-stats?utm_source=allmcps&utm_medium=directory
- Hosted MCP endpoint: https://socialblade-creator-stats.mcpize.run/mcp
- Tags (5 max): socialblade, creator analytics, influencer vetting, youtube, tiktok
- Pricing model: Freemium. Notes: Free 50 calls/month, Pro $9/month for 1,234 calls, Business $29/month for 3,977 calls, or $0.01 USDC on Base per call via x402.
- Auth: Other (Bearer MCPize key, or keyless x402 payment challenge). No account needed to call; no login or cookies to read data.
- License: MIT. Maintenance: Actively maintained. Support: https://github.com/benthepythondev00/socialblade-creator-stats/issues
- Compatible clients: Claude Desktop, Cursor, Claude Code, VS Code, Windsurf, Cline
- Install command/args: leave empty. This is a hosted remote server; AllMCPs verifies the remote endpoint directly instead of guessing tools from the README.

## Checked before writing (2026-12-21, evidence/premise-2026-12-21.txt)

- Not listed: https://allmcps.com/browse?q=socialblade shows 30 fuzzy social servers and no SocialBlade Creator Stats; AllMCPs `search_mcp_servers` for socialblade, creator analytics, influencer vetting and youtube analytics does not return this server.
- Listing is free, no account needed to browse or submit; ownership is claimed after approval from the email claim link.
- No AllMCPs session, key or contact email is held by the engine. No signup was created and none is needed for the agent submit path.
- Live product: tools/list on the MCPize endpoint returns 18 read-only tools; MCPize page shows Free 50/month, Pro $9/1,234, Business $29/3,977.

## Submit (only after the ship slot says ship, with Ben's email from the card)

Preferred path, the directory's own agent path (one submission only; the tool terms say submit each server once):

```bash
curl -sS -X POST https://allmcps.com/api/mcp \
  -H 'Content-Type: application/json' -H 'Accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"submit_mcp_server","arguments":{
    "name":"SocialBlade Creator Stats",
    "url":"https://github.com/benthepythondev00/socialblade-creator-stats",
    "description":"Creator analytics for sponsorship vetting: SocialBlade grade, ranks, 15-day history and 7/30/90-day gains for YouTube, TikTok, Instagram and Twitch.",
    "category":"🌐 Social Media",
    "email":"<Ben's monitored inbox from the needs_ben card>",
    "websiteUrl":"https://mcpize.com/mcp/socialblade-creator-stats?utm_source=allmcps&utm_medium=directory",
    "tags":["socialblade","creator analytics","influencer vetting","youtube","tiktok"],
    "pricingModel":"freemium",
    "pricingNotes":"Free 50 calls/month, Pro $9/month for 1,234 calls, Business $29/month for 3,977 calls, or keyless pay-per-call at $0.01 USDC on Base via x402 (HTTP 402, no account or API key).",
    "authType":"other",
    "license":"MIT",
    "maintenanceStatus":"active",
    "compatibleClients":["claude-desktop","cursor","claude-code","vs-code","windsurf","cline"],
    "supportUrl":"https://github.com/benthepythondev00/socialblade-creator-stats/issues"
  }}}'
```

The MCP schema has no remote-endpoint field (AllMCPs detects and verifies the hosted endpoint from the repository/README); the web form's extra "Hosted MCP endpoint" field takes `https://socialblade-creator-stats.mcpize.run/mcp` on the fallback path.

Fallback path if the MCP call fails: open https://allmcps.com/submit in the engine browser, paste the repository URL into "Repository or website URL", press Prefill, then fill Server name, Category (Social Media), Short description, Contact email, Website, Tags, Pricing (Freemium), Auth (Other), License (MIT), Maintenance status (Actively maintained), Compatible clients, Support link and Hosted MCP endpoint from kit.json, pass the security check and press "Submit for review". Do not send both paths: one submission only.

## Record separately after submitting

- staged: this kit, before any submission.
- submitted: the submit_mcp_server response (keep the full response in evidence/allmcps-submit-<date>.json). Status becomes pending_review, not verified_public.
- pending_review: AllMCPs reviews in queue; approval arrives by email with a claim link. Do not resubmit while pending.
- verified_public: only after the anonymous read-back passes:

```bash
curl -sS -o /dev/null -w '%{http_code}\n' https://allmcps.com/mcp/<slug-from-the-approval-email-or-response>
curl -sS -X POST https://allmcps.com/api/mcp -H 'Content-Type: application/json' -H 'Accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"search_mcp_servers","arguments":{"query":"socialblade","limit":10}}}'
```

Record listingStatus, the exact publicUrl, referral visits (utm_source=allmcps), first useful use and paid use separately. Claim ownership from the approval email link when it arrives; claiming is Ben's one click if it needs his inbox sign-in, the engine does everything else.
