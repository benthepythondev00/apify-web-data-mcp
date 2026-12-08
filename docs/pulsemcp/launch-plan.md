# Launch week: PulseMCP Web-Data MCP Servers (PulseMCP)

Date: 2026-12-08

## Day 1
- Merge structured READMEs, precheck validator, and UTM-tagged outbound links (`?utm_source=pulsemcp&utm_medium=directory`) to `main` in `benthepythondev00/apify-web-data-mcp` (engine job `job_015bd921e3a84dd2`).
- Submit the 4 flagship servers on `https://www.pulsemcp.com/submit` using the exact values in `docs/pulsemcp/submission-payloads.json` (Ben's browser step, because Cloudflare HTTP 403 blocks datacenter/automated access to `pulsemcp.com/submit`).
- Verify Official MCP Registry entries remain live at `https://registry.modelcontextprotocol.io/v0/servers?search=benthepythondev00` (30 entries verified 2026-12-08).

## Day 2-3
- Check Google indexing (`site:pulsemcp.com/servers` for `benthepythondev00`, `ad-library-intelligence`, `socialblade-creator-stats`, `reddit-posts-search-comments`, `listingrail`) to confirm PulseMCP published the submitted listings.
- Re-run `PYTHONPATH=. python3 -m scripts.pulsemcp_precheck --live` to confirm all 4 endpoints remain HTTP 200 with 0 schema errors.

## Day 4-7
- Check Listingrail web analytics and MCPize dashboard referrers for `utm_source=pulsemcp&utm_medium=directory`.
- Confirm zero broken outbound links or stale pricing copy across the 4 submitted READMEs.

## Measure
- Indexed listings on PulseMCP: 4 of 4 submitted servers live by day 7.
- Referral visits (`utm_source=pulsemcp&utm_medium=directory` + `pulsemcp.com` referrer): pass target >= 5 referral visits within 30 days (by 2027-01-07); kill further PulseMCP effort if < 5 visits at day 30.
- Paid conversions via MCPize or Listingrail: track indirectly over the 30-day window (budget $0).
