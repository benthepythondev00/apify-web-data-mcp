# Example Prompts for Website Status Checker MCP

Copy and paste these prompts into Claude Desktop, Claude Code, Cursor, VS Code, Windsurf, Codex CLI, or ChatGPT after connecting the MCP server.

## 1. Quick uptime and status check
> Check the live status of `https://apify.com`, `https://example.com`, `http://github.com`, and `https://example.com/status-check-404-probe`. Report each URL's HTTP status code, latency in milliseconds, final URL after redirects, redirect count, and page title.

## 2. SLA latency and outage triage
> Run `monitor_uptime_sla` on our top 10 landing pages with a 500 ms response-time budget, `require2xxOnly: true`, and `maxRedirects: 1`. List every critical or warning URL first with its exact failure flags.

## 3. Post-migration SEO redirect audit
> Use `audit_redirects_and_seo` on these legacy campaign URLs and flag every broken 4xx/5xx URL, every redirect chain with 1 or more hops, any cross-domain redirect, and any HTML page missing a `<title>` tag.

## 4. Executive domain portfolio health report
> Run `summarize_domain_portfolio` across our client domains and give me the overall uptime rate, average and p95 latency in ms, status code distribution, server header breakdown, and the three slowest endpoints.
