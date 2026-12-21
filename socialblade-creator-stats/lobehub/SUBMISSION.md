# LobeHub MCP Marketplace submission kit: SocialBlade Creator Stats

Store: LobeHub MCP Marketplace (https://lobehub.com/mcp)
Product: SocialBlade Creator Stats: Influencer Vetting & Creator Analytics
MCPize listing: https://mcpize.com/mcp/socialblade-creator-stats
Manifest repository: https://github.com/benthepythondev00/socialblade-creator-stats
Identifier: `benthepythondev00-socialblade-creator-stats`
Version: 2.14.7
MCP endpoint: https://socialblade-creator-stats.mcpize.run/mcp

## Copy

- Name: SocialBlade Creator Stats: Influencer Vetting & Creator Analytics
- Description (327 characters): Creator analytics and content research in 18 read-only tools: SocialBlade grade, ranks, 15-day history, 7/30/90-day gains and spike dates for YouTube, TikTok, Instagram and Twitch, plus Snapchat, X, Pinterest and content sources. Hosted remote MCP on MCPize: Free 50 calls/mo, Pro $9/mo, Business $29/mo or $0.01 x402 per call.
- Category: social
- Tags (9): socialblade, creator analytics, influencer vetting, youtube, tiktok, instagram, twitch, creator stats, remote mcp
- Icon (512x512 PNG, HTTP 200): https://raw.githubusercontent.com/benthepythondev00/apify-web-data-mcp/main/socialblade-creator-stats/icon.png
- Homepage: https://mcpize.com/mcp/socialblade-creator-stats
- Cloud endpoint: https://socialblade-creator-stats.mcpize.run/mcp
- Pricing: Free 50 calls/month, Pro $9/month, Business $29/month, or $0.01 USDC on Base per call through x402.

## Tools (18, read-only, read from the live server on 2026-12-21)

- SocialBlade and creator analytics: `get_creator_stats`, `get_top_creators`, `get_instagram_videos`, `get_snapchat_profile`, `get_snapchat_stories`, `get_x_profile`, `get_x_post`, `search_pinterest`, `get_pinterest_pins`, `get_pinterest_profile`
- Content research: `get_devto_latest_articles`, `get_devto_top_articles`, `get_devto_top_articles_by_org`, `search_europeana`, `list_metmuseum_departments`, `search_nasa_images`, `search_peertube_videos`, `search_mangadex_titles`

## Checked before writing (2026-12-21)

- Public plugin API `https://market.lobehub.com/api/v1/plugins/benthepythondev00-socialblade-creator-stats` answered HTTP 404 (`Plugin or version not found`). No listing exists for this product or identifier.
- Public page `https://lobehub.com/mcp/benthepythondev00-socialblade-creator-stats` answered HTTP 404.
- LobeHub Marketplace MCP search (`https://lobehub.com/api/mcp`, `lobehub_search_marketplace`, kind `mcp`) for `socialblade` returned `No mcp matched "socialblade".` (total 0). Searches for `creator stats`, `youtube analytics`, `tiktok analytics`, `instagram analytics`, `influencer vetting` and `subscriber count` do not include this product.
- Owner account check with the saved `web-lobehub-com-state.json` browser session: `GET https://lobehub.com/trpc/lambda/market.mcp.listOwnPlugins` returned `data: []` and `supportsPublishing: true`.
- GitHub publisher gate: `GET https://lobehub.com/trpc/lambda/market.mcp.getGithubStatus` returned `connected: false`, `connection: null`, `supportsIsolatedPublisher: true`, `supportsScopedAuth: true`. `lhm github status` reports `Not logged in. Run lhm login first.`
- CLI auth state: `@lobehub/market-cli@0.3.1 auth status --output json` reports `No credentials found`; `~/.lobehub-market` does not exist on this host. `lhm login` and `lhm github connect` both require browser OAuth; no saved GitHub browser session exists and the publish skill says there is no token-only path.
- Shared setup card: the existing open GitHub login card is `need_353eb369f2d54613` (merged under the login card `need_a7f1986eb1974767`). This job reuses that card and does not open a new one.
- Live product probe: `POST https://socialblade-creator-stats.mcpize.run/mcp` answered `initialize` with serverInfo `SocialBlade Creator Stats` version `2.14.7`; keyless `tools/list` returned 18 read-only tools; keyless `tools/call get_creator_stats(@mkbhd)` returned HTTP 402 with an x402 Base USDC challenge for `maxAmountRequired: "10000"` ($0.01). Full probe in `evidence/live-probe-2026-12-21.txt`.
- Manifest repo state: `https://github.com/benthepythondev00/socialblade-creator-stats` currently carries an older `lhm.plugin.json` (version 1.0.2, 5 tools, Free 100/mo, Pro $9/1,000, Business $29/5,000). This kit updates the owner declaration to the live 18 tools and current prices before first publish, using `--dir socialblade-creator-stats/lobehub` or by syncing the repo files after login.
- No account creation, signup, paid upgrade, listing fee or workaround was attempted. No submission attempt was made.

## Publish (after Ben logs in to GitHub on the existing shared card)

1. Run `lhm login` with a job-local `HOME` (the host `~/.lobehub-market` is not writable in the worker sandbox) and the saved LobeHub browser session; confirm `lhm auth status --output json` shows `user.status: authenticated`.
2. Confirm `lhm github status` shows `benthepythondev00` connected with `read:org`, `read:user` and `user:email` scopes.
3. Sync this folder's `lhm.plugin.json`, `package.json`, `README.md` and `LICENSE` to `https://github.com/benthepythondev00/socialblade-creator-stats` so repository enrichment shows the current 18-tool copy instead of the older Gemini CLI extension copy.
4. After the required new-listing approval, publish from the public repository and this local metadata folder:

```bash
npx -y @lobehub/market-cli@0.3.1 plugin publish https://github.com/benthepythondev00/socialblade-creator-stats \
  --dir socialblade-creator-stats/lobehub --output json
```

5. Read back anonymously and record listingStatus, publicUrl and receipt separately:

```bash
curl -sS https://market.lobehub.com/api/v1/plugins/benthepythondev00-socialblade-creator-stats
curl -sS -o /dev/null -w '%{http_code}\n' https://lobehub.com/mcp/benthepythondev00-socialblade-creator-stats
```

Do not resubmit while pending or live. LobeHub allows 10 publish/import attempts per account per hour; retry the same initial identifier/version only if a publish request timed out ambiguously.
