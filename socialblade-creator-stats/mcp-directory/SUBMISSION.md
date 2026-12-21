# MCP.Directory submission kit: SocialBlade Creator Stats

Store: MCP.Directory (https://mcp.directory)
Store key: mcp-directory-socialblade-creator-stats
Product: SocialBlade Creator Stats
GitHub Repository URL submitted: https://github.com/benthepythondev00/socialblade-creator-stats
Short Description submitted (82 chars): SocialBlade creator stats: YouTube, TikTok, Instagram & Twitch gains. $0.01 x402
npm/PyPI/email: left empty (all optional on the form)

## Checked before submitting (2026-12-21)

- Anonymous search `https://mcp.directory/?q=socialblade` returned no `socialblade` match.
- Direct URLs answered 404 before submission: `https://mcp.directory/servers/io.github.benthepythondev00/socialblade-creator-stats` and `https://mcp.directory/server/socialblade-creator-stats`. Not already auto-listed; the submit page also says already-listed servers can be claimed instead, which did not apply.
- GitHub repo `benthepythondev00/socialblade-creator-stats` exists (HTTP 200), description: "Subscriber and follower history, 7/30/90-day gains and spike dates for YouTube, TikTok, Instagram and Twitch creators. Hosted MCP server, bring your MCPize key."
- Live endpoint probe: `POST https://socialblade-creator-stats.mcpize.run/mcp` `initialize` answered HTTP 200, serverInfo name "SocialBlade Creator Stats", version "2.14.7". See `evidence/live-probe-2026-12-21.txt`.
- No fee, signup, paid upgrade or account change. Form label: "Submit for Review"; page promises auto-pull from GitHub and publish within 24 hours.

## Submission (2026-12-21)

Filled https://mcp.directory/submit with the GitHub URL and short description above and pressed "Submit for Review". The page answered: "Server Submitted! We'll review your server and publish it within 24 hours."

listingStatus: pending_review
publicUrl: (none yet — expected slug https://mcp.directory/servers/socialblade-creator-stats answered 404 immediately after submission, before the promised 24h review)

## Read-back (do not resubmit while pending or live)

```bash
curl -sL -o /dev/null -w '%{http_code}\n' https://mcp.directory/servers/socialblade-creator-stats
curl -sL "https://mcp.directory/servers?q=socialblade"
```

Record referral, first useful use and paid use separately once live. Next check after 24h.
