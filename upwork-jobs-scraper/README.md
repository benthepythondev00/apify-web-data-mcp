# Upwork Jobs Scraper MCP Wrapper Kit (MIT)

Upwork Jobs Scraper MCP is an open-source, MIT-licensed Model Context Protocol (MCP) stdio wrapper and hosted MCP configuration kit for the [Upwork Jobs Scraper - Job Alerts & Client Details, No Login](https://apify.com/benthepythondev/upwork-jobs-scraper) Actor on Apify. It connects Claude Desktop, Claude Code, Cursor, VS Code, Windsurf, Codex CLI, and OpenAI Agents SDK to live public Upwork job posts without an Upwork account or cookies, returning full descriptions, hourly rates, fixed budgets, skills, proposals, and client spend, hires, rating, and payment verification.

- **Runtimes:** Zero-dependency Node.js (`>= 18`, `src/server.mjs`) and Python (`>= 3.10`, `python/upwork_jobs_mcp.py`)
- **Apify Actor:** [benthepythondev/upwork-jobs-scraper](https://apify.com/benthepythondev/upwork-jobs-scraper) (Actor ID `xa6Mta2IWpH8pwMEi`, 355 total runs, build `1.0.26`)
- **Hosted Apify MCP:** `https://mcp.apify.com/?actors=benthepythondev/upwork-jobs-scraper`
- **REST Endpoint:** `POST https://api.apify.com/v2/acts/benthepythondev~upwork-jobs-scraper/run-sync-get-dataset-items?clean=true&format=json`
- **Companion templates:** [n8n and Make.com workflow templates](https://github.com/benthepythondev00/upwork-jobs-scraper-n8n-make-templates)
- **License:** MIT (`LICENSE`)
- **Author:** [benthepythondev00](https://github.com/benthepythondev00)
- **Last verified:** 2026-12-25 (live Apify run `9Zq39LKqFahOb7ww3`, dataset `BEgUU9sChdupOjGFd`, 3 `python developer` jobs with client details)

## Why use this instead of building a custom Upwork scraper?

| Requirement | DIY Upwork Scraper | Upwork Jobs Scraper on Apify |
|---|---|---|
| Login and cookies | Maintaining session cookies and risking account suspension | No Upwork login, no cookies, no Upwork account required; reads public job board data |
| Anti-bot and pacing | Managing residential Chrome sessions and backoff retries | Handled in the Apify Actor runtime; authenticate only with `APIFY_TOKEN` |
| Client intelligence | Extra per-job detail requests and fragile HTML parsing | Built-in `includeClientDetails: true` returns `clientTotalSpent`, `clientHires`, `clientRating`, `clientPaymentVerified`, and `proposals` |
| Alert deduplication | Re-scraping old jobs on every hourly poll | Built-in `postedWithinHours` fetches newest-first and stops at older jobs; empty runs incur $0 result charges |
| Pricing predictability | Uncapped browser compute and proxy bills | Pay-per-event: $4.00 per 1,000 jobs on Free ($3.40 on Business+), client details included |

This project is an independent open-source wrapper and is not affiliated with Upwork.

## What tools does this MCP server provide?

| Tool | Purpose | Key arguments |
|---|---|---|
| `search_upwork_jobs` | Search public Upwork jobs by keyword(s) or pasted Upwork search URLs with recency, type, level, and country filters | `queries`, `maxJobsPerQuery`, `postedWithinHours`, `jobType`, `experienceLevels`, `clientCountries`, `sortBy`, `includeClientDetails`, `maxTotalChargeUsd` |
| `scrape_upwork_search_urls` | Read 1 to 20 pasted browser-filtered `upwork.com` job-search URLs preserving budget, skill (`ontology_skill_uid`), category, and location filters | `searchUrls`, `maxJobsPerQuery`, `postedWithinHours`, `includeClientDetails`, `maxTotalChargeUsd` |
| `find_qualified_client_jobs` | Search Upwork jobs and filter/rank leads by client quality (payment verification, minimum total spend, minimum rating, maximum proposals) | `queries`, `requirePaymentVerified` (default true), `minClientTotalSpent` (default 1000), `minClientRating` (default 4.0), `maxProposals`, `postedWithinHours`, `maxJobsPerQuery` |
| `summarize_upwork_market` | Aggregate a search into hourly vs fixed counts, experience-level split, median/min/max hourly rates and fixed budgets, average proposals, payment-verified share, top skills, and top client job | `queries`, `postedWithinHours`, `jobType`, `experienceLevels`, `clientCountries`, `maxJobsPerQuery` |

## Quick start (2 minutes)

1. Get your Apify API token from [Apify Console Integrations](https://console.apify.com/settings/integrations) and review the Actor on [Apify Store](https://apify.com/benthepythondev/upwork-jobs-scraper).
2. Clone this repository (zero `npm install` or `pip install` needed):

```bash
git clone https://github.com/benthepythondev00/upwork-jobs-scraper-mcp.git
cd upwork-jobs-scraper-mcp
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
    "upwork-jobs-scraper": {
      "command": "node",
      "args": ["/ABSOLUTE/PATH/TO/upwork-jobs-scraper-mcp/src/server.mjs"],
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
claude mcp add upwork-jobs-scraper \
  -e APIFY_TOKEN=YOUR_APIFY_TOKEN \
  -- node "/ABSOLUTE/PATH/TO/upwork-jobs-scraper-mcp/src/server.mjs"
```

Or hosted Apify MCP (Streamable HTTP, no local clone):

```bash
claude mcp add --transport http upwork-jobs-scraper \
  "https://mcp.apify.com/?actors=benthepythondev/upwork-jobs-scraper" \
  --header "Authorization: Bearer YOUR_APIFY_TOKEN"
```

### Cursor (`configs/cursor.mcp.json`) and Windsurf (`configs/windsurf.mcp.json`)

```json
{
  "mcpServers": {
    "upwork-jobs-scraper": {
      "command": "node",
      "args": ["/ABSOLUTE/PATH/TO/upwork-jobs-scraper-mcp/src/server.mjs"],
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
[mcp_servers.upwork-jobs-scraper]
command = "node"
args = ["/ABSOLUTE/PATH/TO/upwork-jobs-scraper-mcp/src/server.mjs"]

[mcp_servers.upwork-jobs-scraper.env]
APIFY_TOKEN = "YOUR_APIFY_TOKEN"
```

### Python runtime alternative

Replace `"command": "node"` and `"src/server.mjs"` with `"command": "python3"` and `"python/upwork_jobs_mcp.py"` in any config above. Both runtimes expose the exact same four MCP tools and JSON-RPC 2.0 interface.

### OpenAI Responses API and Agents SDK

- Hosted MCP JSON payload: `configs/chatgpt-responses-api.json`
- Python Agents SDK stdio script: `configs/openai-agents-sdk.py`
- Ready-to-run prompts: `prompts.md`

## Live sample output (verified 2026-12-25)

Captured from live Apify run `9Zq39LKqFahOb7ww3` (dataset `BEgUU9sChdupOjGFd`, build `1.0.26`, query `"python developer"`). The complete 3-job JSON dataset is committed in `examples/live-sample-jobs.json`.

Excerpt from job `2135903318305942341`:

```json
{
  "jobId": "2135903318305942341",
  "url": "https://www.upwork.com/jobs/~022135903318305942341",
  "title": "Lead Qualification Chatbot Development",
  "jobType": "hourly",
  "experienceLevel": "Intermediate",
  "duration": "1 to 3 months",
  "durationWeeks": 9,
  "workload": "Less than 30 hrs/week",
  "skills": ["Lead Generation", "Python", "JavaScript", "API Development"],
  "publishedAt": "2026-12-24T01:00:11.079Z",
  "proposals": 70,
  "interviewing": 2,
  "invitesSent": 5,
  "clientCountry": "United Kingdom",
  "clientCity": "London",
  "clientPaymentVerified": true,
  "clientTotalSpent": 90339.05,
  "clientHires": 128,
  "clientActiveHires": 7,
  "clientHoursBilled": 1004.5,
  "clientRating": 4.94,
  "clientReviews": 105,
  "clientMemberSince": "2017-09-14",
  "clientDetailsLoaded": true
}
```

## Apify pay-per-event pricing

Verified from [Upwork Jobs Scraper on Apify](https://apify.com/benthepythondev/upwork-jobs-scraper) on 2026-12-25:

| Apify Plan | Per Saved Job (`apify-default-dataset-item`) | Per 1,000 Jobs | Run Start (`apify-actor-start`, 512 MB) |
|---|---|---|---|
| Free | $0.004 | $4.00 | $0.005 |
| Starter / Bronze | $0.0038 | $3.80 | $0.00475 |
| Scale / Silver | $0.0036 | $3.60 | $0.0045 |
| Business / Gold+ | $0.0034 | $3.40 | $0.00425 |

Client details are included in the per-job price with no extra event. Empty runs save 0 dataset items and incur $0 in result charges (only the run-start event applies). Pass `maxTotalChargeUsd` on any tool call to cap run spend.

## Frequently asked questions

### Do I need an Upwork account or browser cookies?
No. The Apify Actor reads the public Upwork job board without logging in. You only need an Apify API token (`APIFY_TOKEN`).

### How do I poll for new jobs every hour without duplicates?
Pass `postedWithinHours: 1` (or match your polling interval). The Actor searches newest first and stops once it reaches older jobs; if nothing new was posted, the run writes 0 rows and incurs $0 in result charges.

### Can I scrape a filtered Upwork search URL from my browser?
Yes. Use `scrape_upwork_search_urls` (or pass Upwork URLs in `queries` on `search_upwork_jobs`) with up to 20 `upwork.com` job-search URLs. The Actor preserves the URL's filters, including skill filters such as `ontology_skill_uid`.

### Are there ready-to-import n8n and Make.com workflows?
Yes. See the companion MIT repository: [benthepythondev00/upwork-jobs-scraper-n8n-make-templates](https://github.com/benthepythondev00/upwork-jobs-scraper-n8n-make-templates).
