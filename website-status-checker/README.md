# Website Status Checker MCP Wrapper Kit for Apify (MIT)

Website Status Checker MCP is an open-source, MIT-licensed Model Context Protocol (MCP) stdio wrapper and hosted MCP configuration kit for the [Website Status Checker - Uptime URL Monitor](https://apify.com/benthepythondev/website-status-checker) Actor on Apify. It connects Claude Desktop, Claude Code, Cursor, VS Code, Windsurf, Codex CLI, and OpenAI Agents SDK to concurrent cloud HTTP checks (status codes, latency in milliseconds, final URLs after redirects, redirect counts, content metadata, HTML titles, and server headers) in one synchronous call.

- **Runtimes:** Zero-dependency Node.js (`>= 18`, `src/server.mjs`) and Python (`>= 3.10`, `python/website_status_checker_apify_mcp.py`)
- **Apify Actor:** [benthepythondev/website-status-checker](https://apify.com/benthepythondev/website-status-checker) (Actor ID `F4E7qudU81DUx9pGs`, build `1.0.10`, 212+ total runs)
- **Hosted Apify MCP:** `https://mcp.apify.com/?actors=benthepythondev/website-status-checker` (tool `benthepythondev--website-status-checker`)
- **REST Endpoint:** `POST https://api.apify.com/v2/acts/benthepythondev~website-status-checker/run-sync-get-dataset-items?clean=true&format=json`
- **Standby HTTP Endpoint:** `https://benthepythondev--website-status-checker.apify.actor/`
- **Companion templates:** [n8n and Make.com workflow templates](https://github.com/benthepythondev00/apify-website-status-checker-n8n-make-templates)
- **License:** MIT (`LICENSE`)
- **Author:** [benthepythondev00](https://github.com/benthepythondev00)
- **Last verified:** 2026-12-25 (live Apify build `1.0.10` run `LJcfVIdh2WjzcJb6h`, dataset `IQWEEYiJCOyOs9ddc`)

## Why use this instead of ad-hoc curl scripts or local pingers?

| Requirement | Local curl / Custom Scripts | Website Status Checker on Apify |
|---|---|---|
| Concurrent batch checks | Manual loops, timeout tuning, and error handling per URL | Checks 1 to 20 URLs concurrently in one synchronous cloud call with 13 normalized JSON fields per URL |
| Redirect & SEO migration QA | Parsing `Location` headers and `<title>` tags by hand | Built-in `final_url`, `redirect_count`, `domain`, `title`, and `audit_redirects_and_seo` tool flagging broken links, redirect chains, cross-domain hops, and missing titles |
| SLA latency & uptime alerts | Writing custom threshold classifiers and percentile math | Built-in `monitor_uptime_sla` (`ok` / `warning` / `critical`) and `summarize_domain_portfolio` (min, avg, p95, max latency) |
| External vantage point | Checks run from a developer laptop or single office IP | Runs from Apify cloud infrastructure with dataset history, webhooks, and optional Standby HTTP mode |
| Predictable pay-per-event cost | Monthly fixed SaaS seats even for occasional audits | Transparent Apify pay-per-event pricing ($0.001/URL check on Free, down to $0.0008/URL on Gold) with optional `maxTotalChargeUsd` cap |

## What tools does this MCP server provide?

All four tools are read-only (`readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: true`).

| Tool | Purpose | Key arguments |
|---|---|---|
| `check_website_status` | Check 1 to 20 URLs or bare domains concurrently and return all 13 structured fields | `urls`, `maxTotalChargeUsd` |
| `monitor_uptime_sla` | Evaluate URLs against response-time, status-class, and redirect limits (`ok` / `warning` / `critical`) | `urls`, `maxResponseTimeMs`, `require2xxOnly`, `maxRedirects`, `maxTotalChargeUsd` |
| `audit_redirects_and_seo` | Detect 4xx/5xx broken URLs, redirect chains, HTTP-to-HTTPS upgrades, cross-domain hops, and missing `<title>` tags | `urls`, `minRedirects`, `requireTitle`, `expectedFinalDomain`, `maxTotalChargeUsd` |
| `summarize_domain_portfolio` | Aggregate availability percentage, min/avg/p95/max latency, status code breakdown, server hints, and slowest/failed URLs | `urls`, `maxTotalChargeUsd` |

## Quick start (2 minutes)

1. Get your Apify API token from [Apify Console Integrations](https://console.apify.com/settings/integrations) and inspect the Actor on [Apify Store](https://apify.com/benthepythondev/website-status-checker).
2. Clone this repository (no `npm install` or `pip install` needed):

```bash
git clone https://github.com/benthepythondev00/apify-website-status-checker-mcp.git
cd apify-website-status-checker-mcp
```

3. Run the offline test suite to verify both runtimes:

```bash
node --test tests/test_wrapper.mjs
python3 -m unittest discover -s tests -p "test_*.py" -v
```

4. Add the server to your MCP client using the copy-paste configs below, or connect directly to Hosted Apify MCP without cloning.

## Copy-paste MCP client configs

Ready-to-use config files live in `configs/`.

### Hosted Apify MCP (Streamable HTTP, no local clone)

```json
{
  "mcpServers": {
    "apify-website-status-checker": {
      "url": "https://mcp.apify.com/?actors=benthepythondev/website-status-checker",
      "headers": {
        "Authorization": "Bearer YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

### Claude Desktop (`configs/claude-desktop.json`)

```json
{
  "mcpServers": {
    "apify-website-status-checker": {
      "command": "node",
      "args": ["/ABSOLUTE/PATH/TO/apify-website-status-checker-mcp/src/server.mjs"],
      "env": {
        "APIFY_TOKEN": "YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

### Claude Code (`configs/claude-code.md`)

```bash
claude mcp add apify-website-status-checker \
  -e APIFY_TOKEN=YOUR_APIFY_TOKEN \
  -- node "/ABSOLUTE/PATH/TO/apify-website-status-checker-mcp/src/server.mjs"
```

### Cursor (`configs/cursor.mcp.json`) and Windsurf (`configs/windsurf.mcp.json`)

```json
{
  "mcpServers": {
    "apify-website-status-checker": {
      "command": "node",
      "args": ["/ABSOLUTE/PATH/TO/apify-website-status-checker-mcp/src/server.mjs"],
      "env": {
        "APIFY_TOKEN": "YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

### VS Code (`configs/vscode.mcp.json`)

Copy `configs/vscode.mcp.json` into `.vscode/mcp.json`. VS Code prompts for `APIFY_TOKEN` securely instead of storing it in plaintext.

### Codex CLI (`configs/codex-cli.toml`)

```toml
[mcp_servers.apify-website-status-checker]
command = "node"
args = ["/ABSOLUTE/PATH/TO/apify-website-status-checker-mcp/src/server.mjs"]

[mcp_servers.apify-website-status-checker.env]
APIFY_TOKEN = "YOUR_APIFY_TOKEN"
```

### Python runtime alternative

Replace `"command": "node"` and `"src/server.mjs"` with `"command": "python3"` and `"python/website_status_checker_apify_mcp.py"` in any config above. Both runtimes expose the exact same four MCP tools and JSON-RPC 2.0 interface.

### OpenAI Responses API and Agents SDK

- Remote MCP config: `configs/chatgpt-responses-api.json`
- Python Agents SDK stdio script: `configs/openai-agents-sdk.py`
- Ready-to-run prompts: `prompts.md`

## Live sample output (verified 2026-12-25)

Four verbatim live rows from Apify build `1.0.10` run `LJcfVIdh2WjzcJb6h` (dataset `IQWEEYiJCOyOs9ddc`) covering 200 OK, an HTTP-to-HTTPS redirect chain, and a 404 response are committed in `examples/live-sample-status.json`.

Request payload:

```json
{
  "urls": [
    "https://apify.com",
    "https://example.com",
    "http://github.com",
    "https://example.com/status-check-404-probe"
  ]
}
```

Excerpt from `http://github.com` and `https://example.com/status-check-404-probe` (run `LJcfVIdh2WjzcJb6h`, 13 fields per URL):

```json
[
  {
    "input": "http://github.com",
    "url": "http://github.com",
    "final_url": "https://github.com/",
    "domain": "github.com",
    "status_code": 200,
    "ok": true,
    "response_time_ms": 28,
    "redirect_count": 1,
    "content_type": "text/html; charset=utf-8",
    "content_length": 532519,
    "title": "GitHub · Change is constant. GitHub keeps you ahead. · GitHub · GitHub",
    "server": "github.com",
    "error": null
  },
  {
    "input": "https://example.com/status-check-404-probe",
    "url": "https://example.com/status-check-404-probe",
    "final_url": "https://example.com/status-check-404-probe",
    "domain": "example.com",
    "status_code": 404,
    "ok": false,
    "response_time_ms": 18,
    "redirect_count": 0,
    "content_type": "text/html; charset=utf-8",
    "content_length": 577,
    "title": "Example Domain",
    "server": "cloudflare",
    "error": null
  }
]
```

## Apify pay-per-event pricing

Verified from [Website Status Checker on Apify](https://apify.com/benthepythondev/website-status-checker) on 2026-12-25:

| Apify Plan | Per URL Result (`apify-default-dataset-item`) | Per 1,000 URL Checks | Run Start (`apify-actor-start`, per GB) |
|---|---|---|---|
| Free | $0.001 | $1.00 | $0.00005 |
| Bronze | $0.0009 | $0.90 | $0.000045 |
| Silver | $0.00085 | $0.85 | $0.0000425 |
| Gold | $0.0008 | $0.80 | $0.00004 |

## Frequently asked questions

### How many URLs can I check in a single tool call?
Up to 20 URLs per call, matching the Actor's `INPUT_SCHEMA.json` limit (`maxItems: 20`) for fast, predictable runs. For larger domain portfolios, chunk URLs into batches of 20.

### Does Website Status Checker render JavaScript?
No. It performs concurrent direct HTTP requests (with a 30-second per-URL timeout and automatic redirect following) and extracts the server-returned `<title>` tag for fast, low-cost uptime and SEO checks.

### Is there an n8n or Make.com template?
Yes. See the companion MIT-licensed workflow template repository: [benthepythondev00/apify-website-status-checker-n8n-make-templates](https://github.com/benthepythondev00/apify-website-status-checker-n8n-make-templates).
