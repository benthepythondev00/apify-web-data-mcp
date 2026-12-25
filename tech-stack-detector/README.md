# Tech Stack Detector MCP Wrapper Kit (MIT)

Tech Stack Detector MCP is an open-source, MIT-licensed Model Context Protocol (MCP) stdio server and hosted MCP configuration kit for the [Tech Stack Detector - Wappalyzer & BuiltWith Alternative](https://apify.com/benthepythondev/tech-stack-detector) Actor on Apify. It connects Claude Desktop, Claude Code, Cursor, VS Code, Windsurf, Codex CLI, and OpenAI Agents SDK to fast plain-HTTP website technology detection plus DNS MX, SPF, and TXT lookups, returning each domain's email provider, verified SaaS tools, CMS, frameworks, analytics, payments, and CDN at $2.875 per 1,000 sites on Apify Free ($2.30 on Gold+).

- **Runtimes:** Zero-dependency Node.js (`>= 18`, `src/server.mjs`) and Python (`>= 3.10`, `python/tech_stack_detector_mcp.py`)
- **Apify Actor:** [benthepythondev/tech-stack-detector](https://apify.com/benthepythondev/tech-stack-detector) (Actor ID `22HhDGHRTTDrXY5HH`, 5,696 total runs, 62/62 succeeded in 30d, build `1.0.44`)
- **Hosted Apify MCP:** `https://mcp.apify.com/?actors=benthepythondev/tech-stack-detector`
- **REST Endpoint:** `POST https://api.apify.com/v2/acts/benthepythondev~tech-stack-detector/run-sync-get-dataset-items?clean=true&format=json`
- **Companion templates:** [n8n and Make.com workflow templates](https://github.com/benthepythondev00/tech-stack-detector-n8n-make-templates)
- **License:** MIT (`LICENSE`)
- **Author:** [benthepythondev00](https://github.com/benthepythondev00)
- **Last verified:** 2026-12-25 (live Apify runs `jH2Z62dmrp3SWfbHU` and `8KnYcbe8XA3rbYSZL`: `stripe.com`, `vercel.com`, `allbirds.com`, `notion.so`)

## How does Tech Stack Detector compare to Wappalyzer, BuiltWith, and TheirStack?

Pricing and feature snapshots verified from public pricing pages as of 2026-12-25. Disclosure: this repository is maintained by the publisher of [benthepythondev/tech-stack-detector](https://apify.com/benthepythondev/tech-stack-detector) on Apify and is not affiliated with Wappalyzer, BuiltWith, or TheirStack.

| Capability | Tech Stack Detector (Apify) | Wappalyzer Business | BuiltWith Basic / Pro | TheirStack Technographics |
|---|---|---|---|---|
| Entry API pricing (as of 2026-12-25) | $2.875 / 1,000 sites Free ($2.30 / 1,000 Gold+) + $0.00005 run start | $450/mo for 20,000 API lookups ($22.50 / 1,000; $4,500/yr) | $295/mo Basic (2 techs) / $495/mo Pro (~20k API; $4,950/yr) | $19/mo for 500 lookups ($38 / 1,000) to $225/mo ($6.75 / 1,000) |
| DNS MX/SPF email provider lookup | Included (`Google Workspace`, `Microsoft 365`, `Zoho`, `SendGrid`, `Postmark`, `Amazon SES`) | Separate plan / not included in base page lookup | Included in higher tiers | Job-posting + tech focus |
| DNS TXT SaaS verification signals | Included (`Atlassian`, `DocuSign`, `Slack`, `OpenAI`, `Canva`, `Miro`, `Zoom`) | Not included in standard HTML fingerprint | Partial | Not DNS TXT based |
| Built-in diff / change monitoring | Included (`onlyChanges`, `monitorId`, `seedOnly` baseline) | Separate alert credits | Paid monitoring tier | Separate alert workflow |
| Unreachable websites billed? | $0 (logged in `FAILED_SITES`, excluded from billed dataset) | Counts against API lookup quota | Counts against API quota | Counts against credit quota |
| MCP & agent integration | Native Hosted Apify MCP + MIT Node.js & Python stdio wrapper | REST API only | REST API only | REST API only |

## What tools does this MCP server provide?

| Tool | Purpose | Key arguments |
|---|---|---|
| `detect_tech_stack` | Analyze 1 to 10,000 website URLs or bare domains via plain HTTP + optional DNS MX/SPF/TXT lookup | `urls`, `maxUrls`, `includeDns` (default `true`), `maxTotalChargeUsd` |
| `lookup_email_and_saas_dns` | Extract each domain's DNS-verified email provider, SPF email senders, TXT SaaS verification tokens, CRM/marketing, support chat, and payment stack | `urls`, `maxUrls`, `maxTotalChargeUsd` |
| `filter_domains_by_tech` | Filter and rank domains by required technologies or categories (e.g. `Shopify` + `Microsoft 365`, or `HubSpot` + `Intercom`) with optional exclusions | `urls`, `requiredTechnologies`, `requiredCategories`, `excludedTechnologies`, `matchMode` (`any` or `all`), `includeDns`, `maxUrls`, `maxTotalChargeUsd` |
| `monitor_tech_stack_changes` | Run stateful tech-stack change detection (`onlyChanges: true`) against a saved `monitorId`, returning only `new`, `stack_changed`, or `details_changed` domains | `urls`, `monitorId`, `firstRunMode` (`emitAll` or `seedOnly`), `resetState`, `includeDns`, `maxUrls`, `maxTotalChargeUsd` |
| `summarize_tech_adoption` | Aggregate detected technologies, category prevalence, email provider share, hosting/CDN breakdown, and average technologies per domain | `urls`, `maxUrls`, `includeDns`, `maxTotalChargeUsd` |

## Quick start (2 minutes)

1. Get your Apify API token from [Apify Console Integrations](https://console.apify.com/settings/integrations) and review the Actor on [Apify Store](https://apify.com/benthepythondev/tech-stack-detector).
2. Clone this repository (zero `npm install` or `pip install` needed):

```bash
git clone https://github.com/benthepythondev00/tech-stack-detector-mcp.git
cd tech-stack-detector-mcp
```

3. Run the offline test suite to verify both runtimes:

```bash
node --test tests/test_wrapper.mjs
python3 -m unittest discover -s tests -p "test_*.py" -v
```

4. Add the server to your MCP client using the copy-paste configs below (or connect directly to the hosted Apify MCP endpoint without cloning).

## Copy-paste MCP client configs

Ready-to-use config files live in `configs/`.

### Claude Desktop (`configs/claude-desktop.json`)

```json
{
  "mcpServers": {
    "tech-stack-detector": {
      "command": "node",
      "args": ["/ABSOLUTE/PATH/TO/tech-stack-detector-mcp/src/server.mjs"],
      "env": {
        "APIFY_TOKEN": "YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

### Claude Code (`configs/claude-code.md`)

Local stdio wrapper:

```bash
claude mcp add tech-stack-detector \
  -e APIFY_TOKEN=YOUR_APIFY_TOKEN \
  -- node "/ABSOLUTE/PATH/TO/tech-stack-detector-mcp/src/server.mjs"
```

Or hosted Apify MCP (Streamable HTTP, no local clone):

```bash
claude mcp add --transport http tech-stack-detector \
  "https://mcp.apify.com/?actors=benthepythondev/tech-stack-detector" \
  --header "Authorization: Bearer YOUR_APIFY_TOKEN"
```

### Cursor (`configs/cursor.mcp.json`) and Windsurf (`configs/windsurf.mcp.json`)

```json
{
  "mcpServers": {
    "tech-stack-detector": {
      "command": "node",
      "args": ["/ABSOLUTE/PATH/TO/tech-stack-detector-mcp/src/server.mjs"],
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
[mcp_servers.tech-stack-detector]
command = "node"
args = ["/ABSOLUTE/PATH/TO/tech-stack-detector-mcp/src/server.mjs"]

[mcp_servers.tech-stack-detector.env]
APIFY_TOKEN = "YOUR_APIFY_TOKEN"
```

### Python runtime alternative

Replace `"command": "node"` and `"src/server.mjs"` with `"command": "python3"` and `"python/tech_stack_detector_mcp.py"` in any config above. Both runtimes expose the exact same five MCP tools and JSON-RPC 2.0 interface.

### OpenAI Responses API and Agents SDK

- Hosted MCP JSON payload: `configs/chatgpt-responses-api.json`
- Python Agents SDK stdio script: `configs/openai-agents-sdk.py`
- Ready-to-run prompts: `prompts.md`

## Live sample output (verified 2026-12-25)

Captured from live Apify runs `jH2Z62dmrp3SWfbHU` (dataset `XRhddygk3eCW1TaM8`: `stripe.com`, `vercel.com`) and `8KnYcbe8XA3rbYSZL` (dataset `z06nhfnVcy9ZbYyBv`: `allbirds.com`, `notion.so`) on build `1.0.44`. The complete 4-domain JSON dataset is committed in `examples/live-sample-tech-stacks.json`.

Summary of the 4 verified domains:

| Domain | Technologies | Email Provider (DNS) | Platform / Framework | Key SaaS Verifications (DNS TXT) | Analysis Time |
|---|---|---|---|---|---|
| `stripe.com` | 13 | Google Workspace | Nginx, Stripe | Atlassian, DocuSign, OpenAI, Canva, Microsoft 365 | 180 ms |
| `vercel.com` | 17 | Google Workspace, Amazon SES, SendGrid, Postmark, Salesforce | Next.js, Vercel | Stripe, DocuSign, Zoom, OpenAI, Microsoft 365 | 314 ms |
| `allbirds.com` | 13 | Microsoft 365 | Shopify, Cloudflare, Google Analytics, Amplitude | DocuSign, Miro, Apple, Google Search Console | 511 ms |
| `notion.so` | 12 | none detected | Contentful, React, Next.js, Cloudflare, HubSpot, Intercom, Zendesk, Drift | Google Search Console, Facebook | 296 ms |

Excerpt from `allbirds.com`:

```json
{
  "url": "https://allbirds.com",
  "domain": "allbirds.com",
  "success": true,
  "technology_count": 13,
  "categories": {
    "E-commerce": ["Shopify"],
    "CDN": ["Cloudflare"],
    "Analytics": ["Google Analytics", "Amplitude"],
    "Tag Manager": ["Google Tag Manager"],
    "Payment": ["PayPal"],
    "Security": ["reCAPTCHA", "hCaptcha"],
    "Email": ["Microsoft 365"],
    "SaaS verification": ["Google Search Console", "Apple", "DocuSign", "Miro"]
  },
  "server": "cloudflare",
  "status_code": 200,
  "redirect_url": "https://www.allbirds.com/",
  "ssl": true,
  "analysis_time_ms": 511
}
```

## Apify pay-per-event pricing

Verified from [Tech Stack Detector on Apify](https://apify.com/benthepythondev/tech-stack-detector) on 2026-12-25:

| Apify Plan | Per Reachable Website (`apify-default-dataset-item`) | Per 1,000 Websites | Run Start (`apify-actor-start`) |
|---|---|---|---|
| Free | $0.002875 | $2.875 | $0.00005 |
| Bronze | $0.0025875 | $2.5875 | $0.000045 |
| Silver | $0.00244375 | $2.44375 | $0.0000425 |
| Gold+ | $0.0023 | $2.30 | $0.00004 |

Unreachable websites are kept out of the billed dataset and written to the key-value store record `FAILED_SITES` at $0. Pass `maxTotalChargeUsd` on any tool call to cap run spend.

## Frequently asked questions

### Does Tech Stack Detector require a headless browser or third-party API key?
No. It analyzes HTTP headers, HTML, script sources, CSS links, meta tags, and DNS MX/SPF/TXT records in parallel over plain HTTP. You only need an Apify API token (`APIFY_TOKEN`).

### How does it detect Google Workspace, Microsoft 365, and internal SaaS tools?
When `includeDns` is `true` (default), the Actor queries the bare domain's DNS MX records (mailbox host), SPF TXT records (authorized email senders such as SendGrid, Postmark, Amazon SES, or HubSpot), and TXT domain-verification tokens (such as Atlassian, DocuSign, OpenAI, Slack, Miro, and Canva). Those matches carry `detectedBy: "dns"`.

### How do I track competitor or prospect tech-stack changes without duplicate alerts?
Call `monitor_tech_stack_changes` with a fixed `monitorId` (for example `"competitor-stack-weekly"`). Set `firstRunMode: "seedOnly"` on the initial run to store a silent baseline in your Apify key-value store (`tech-stack-monitor-state`). Subsequent runs emit only `new`, `stack_changed`, or `details_changed` domains along with `added_technologies` and `removed_technologies`.

### Are there ready-to-import n8n and Make.com workflows?
Yes. See the companion MIT repository: [benthepythondev00/tech-stack-detector-n8n-make-templates](https://github.com/benthepythondev00/tech-stack-detector-n8n-make-templates).
