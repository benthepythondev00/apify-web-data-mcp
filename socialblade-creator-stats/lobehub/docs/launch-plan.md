# Launch week: SocialBlade Creator Stats (lobehub)

Date: 2026-12-21

Status: submission kit staged in `socialblade-creator-stats/lobehub/` (manifest, package metadata, README, submission notes, listing research and frame). Not listed and not submitted yet. LobeHub first publish needs the isolated GitHub publisher connection; the saved LobeHub session works as `benthepythondev`, the CLI has no credentials on this host, and the shared GitHub login card `need_353eb369f2d54613` (merged under `need_a7f1986eb1974767`) is waiting on Ben. No listing fee is stated.

## Day 1

- Ben (one time): on the existing shared GitHub login card, press "Log in with me" and log in to GitHub as `benthepythondev00` (password and 2FA), then press "I'm logged in". No command, cookie paste, signup or spend.
- Engine (after login): complete `lhm login` with the saved LobeHub session in a job-local HOME, confirm `lhm github status` shows `benthepythondev00` connected with `read:user`, `read:org` and `user:email`, sync `lhm.plugin.json`, `package.json`, `README.md` and `LICENSE` to `https://github.com/benthepythondev00/socialblade-creator-stats`, and publish only after the required new-listing approval.
- Draft only for Ben, not sent by the engine: no outbound post while no public buyer URL exists.

## Day 2-3

- Engine: after approval run `npx -y @lobehub/market-cli@0.3.1 plugin publish https://github.com/benthepythondev00/socialblade-creator-stats --dir socialblade-creator-stats/lobehub --output json`; read back `https://market.lobehub.com/api/v1/plugins/benthepythondev00-socialblade-creator-stats` and `https://lobehub.com/mcp/benthepythondev00-socialblade-creator-stats` anonymously and record listingStatus, publicUrl and receipt separately. Never resubmit while pending or live.
- Engine: confirm the public listing shows the exact name, 18 tools, icon, category `social`, cloud endpoint and description; if enrichment still shows the older Gemini CLI copy, run `lhm plugin update --dir socialblade-creator-stats/lobehub` once within the 10 publish attempts per account per hour budget.
- Draft only for Ben: one short community note with a creator-vetting prompt and the LobeHub listing link; the engine never posts it.

## Day 4-7

- Engine: read LobeHub search ranks for `socialblade`, `creator stats`, `youtube analytics`, `tiktok analytics`, `influencer vetting` and `subscriber count`, and append them under `## Rank after live` in `docs/listing-research.md`.
- Engine: record LobeHub `installCount` from the public plugin API and any referral visits from `lobehub.com/mcp/...` to the MCPize listing. Record first useful use (an anonymous tools/list or get_creator_stats call from a new user) and paid use (first x402 settlement or MCPize subscription) separately.

## Measure

- Public plugin API HTTP 200 and public page HTTP 200 showing the exact name and 18 tools: by day 3 after GitHub login and approval
- LobeHub rank `#1` for `socialblade`; top 100 for `creator stats`, `youtube analytics` or `tiktok analytics`: by day 30
- LobeHub installs: at least 1 by day 14 and at least 3 by day 30
- First useful use from the listing: at least 1 anonymous tools/list or get_creator_stats call by day 30; if 0 installs and 0 calls at day 30, keep the staged kit and do not repeat LobeHub submissions for other servers without a new signal
- Paid use from the listing: first x402 settlement or paid MCPize plan tracked separately by day 30
