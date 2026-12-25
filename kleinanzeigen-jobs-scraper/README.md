# Kleinanzeigen Jobs Scraper MCP Server (MIT, Zero-Dependency Node.js + Python)

**Last updated:** 2026-12-25 | **Author:** [benthepythondev00](https://github.com/benthepythondev00) | **License:** MIT

Kleinanzeigen Jobs Scraper MCP is an open-source Model Context Protocol (MCP) wrapper for **[Kleinanzeigen Jobs Scraper - German Local Job Ads](https://apify.com/benthepythondev/kleinanzeigen-jobs-scraper)** on Apify (`benthepythondev/kleinanzeigen-jobs-scraper`, Actor ID `171kI4RBHtaDNb4xI`). It lets AI assistants such as Claude Desktop, Claude Code, Cursor, VS Code, Windsurf, Codex CLI, and OpenAI Agents search German local, SME, hospitality, care, logistics, and mini-job ads (Stellenangebote) on `kleinanzeigen.de` without login or cookies, returning job title, category, employment type (`Vollzeit`, `Teilzeit`, `Minijob`), salary in EUR when stated, experience level, employer name, postal code (PLZ), city, posting date, full description, and listing URL.

## Quick start: how do I connect this MCP server?

You can connect either through the **Hosted Apify MCP** endpoint (Streamable HTTP, zero local install) or by running this **MIT stdio wrapper** locally with Node.js >= 18 or Python >= 3.10. Both paths use an Apify API token from [console.apify.com/settings/integrations](https://console.apify.com/settings/integrations).

### Option 1: Hosted Apify MCP (Streamable HTTP)

Point any MCP client that supports Streamable HTTP at:

```text
https://mcp.apify.com/?actors=benthepythondev/kleinanzeigen-jobs-scraper
```

For Claude Code:

```bash
claude mcp add --transport http kleinanzeigen-jobs-scraper \
  "https://mcp.apify.com/?actors=benthepythondev/kleinanzeigen-jobs-scraper" \
  --header "Authorization: Bearer $APIFY_TOKEN"
```

### Option 2: Local MIT stdio wrapper (Node.js or Python, zero npm/pip packages)

```bash
git clone https://github.com/benthepythondev00/kleinanzeigen-jobs-scraper-mcp.git
cd kleinanzeigen-jobs-scraper-mcp
export APIFY_TOKEN="your_apify_token_here"

# Verify offline tests (Node.js + Python)
node --test tests/test_wrapper.mjs
python3 -m unittest discover -s tests -p "test_*.py" -v
```

Add to **Claude Desktop** (`claude_desktop_config.json`), **Cursor** (`.cursor/mcp.json`), or **Windsurf**:

```json
{
  "mcpServers": {
    "kleinanzeigen-jobs-scraper": {
      "command": "node",
      "args": ["/ABSOLUTE/PATH/TO/kleinanzeigen-jobs-scraper-mcp/src/server.mjs"],
      "env": {
        "APIFY_TOKEN": "YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

Ready-to-paste client configs are included in [`configs/`](./configs/):
- [`configs/claude-desktop.json`](./configs/claude-desktop.json)
- [`configs/claude-code.md`](./configs/claude-code.md)
- [`configs/cursor.mcp.json`](./configs/cursor.mcp.json)
- [`configs/vscode.mcp.json`](./configs/vscode.mcp.json)
- [`configs/windsurf.mcp.json`](./configs/windsurf.mcp.json)
- [`configs/codex-cli.toml`](./configs/codex-cli.toml)
- [`configs/chatgpt-responses-api.json`](./configs/chatgpt-responses-api.json)
- [`configs/openai-agents-sdk.py`](./configs/openai-agents-sdk.py)

## What MCP tools are included?

Every tool is annotated read-only (`readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: true`) and calls `POST https://api.apify.com/v2/acts/benthepythondev~kleinanzeigen-jobs-scraper/run-sync-get-dataset-items` with German residential proxy defaults (`apifyProxyGroups: ["RESIDENTIAL"]`, `apifyProxyCountry: "DE"`).

| Tool | Purpose | Key Parameters |
|---|---|---|
| `search_kleinanzeigen_jobs` | Search German local job ads by role keyword, PLZ or city, radius, and employment type | `keyword`, `locationCode`, `radiusKm`, `employmentType`, `fetchDetails`, `maxResults`, `maxTotalChargeUsd` |
| `scrape_kleinanzeigen_search_urls` | Scrape 1 to 20 pasted browser-filtered `kleinanzeigen.de` jobs-search URLs | `startUrls`, `employmentType`, `fetchDetails`, `maxResults`, `maxTotalChargeUsd` |
| `find_local_jobs_with_filters` | Search and filter returned rows by disclosed EUR salary, employment type, employer, city/PLZ, or category | `keyword`, `locationCode`, `requireSalary`, `minSalaryEur`, `employmentTypeContains`, `companyContains`, `cityOrPlzContains`, `jobCategoryContains` |
| `summarize_kleinanzeigen_job_market` | Aggregate unique employers, salary disclosure rate, average disclosed salary, employment types, top categories, and locations | `keyword`, `locationCode`, `radiusKm`, `startUrls`, `maxResults` |

## What does live sample output look like?

The file [`examples/live-sample-jobs.json`](./examples/live-sample-jobs.json) contains unmodified rows returned by Apify run `JF1hra3WD21bs7dyZ` (executed `2026-12-22T21:04:50Z`, dataset `Xir3tLwHVEPUNwgVR`):

```json
[
  {
    "ad_id": "1815601174",
    "title": "Erzieher*innen für multiprofessionelle Tempelhofer Kita gesucht!",
    "company": "Elvira Wabnik",
    "job_category": "Erzieher/-in",
    "employment_type": "Teilzeit",
    "experience": "Ohne Berufserfahrung",
    "salary_eur": null,
    "plz": "12099",
    "city": "Tempelhof",
    "url": "https://www.kleinanzeigen.de/s-anzeige/erzieher-innen-fuer-multiprofessionelle-tempelhofer-kita-gesucht-/1815601174-123-3409"
  },
  {
    "ad_id": "3606067719",
    "title": "Fahrscheinkontrolleur (m|w|d) | Bis 2.900 | Qu|Berlin Mariendorf",
    "company": "Theo Hage",
    "job_category": "Weitere Berufe",
    "employment_type": null,
    "salary_eur": 2900,
    "plz": "12105",
    "city": "Tempelhof",
    "posted_date": "Heute, 22:00",
    "url": "https://www.kleinanzeigen.de/s-anzeige/fahrscheinkontrolleur-m-w-d-bis-2-900-qu-berlin-mariendorf/3606067719-109-3408"
  }
]
```

## How is Kleinanzeigen Jobs Scraper priced on Apify?

Verified `2026-12-25` via the Apify API (`benthepythondev/kleinanzeigen-jobs-scraper`, Pay per Event):

| Apify Plan Tier | Price per Job | Cost per 1,000 Jobs | Actor Start |
|---|---|---|---|
| Free | `$0.005` | `$5.00` | `$0.00005` / GB |
| Bronze / Starter | `$0.0045` | `$4.50` | `$0.000045` / GB |
| Silver / Scale | `$0.00425` | `$4.25` | `$0.0000425` / GB |
| Gold / Business | `$0.004` | `$4.00` | `$0.00004` / GB |
| Platinum | `$0.00375` | `$3.75` | `$0.0000375` / GB |
| Diamond | `$0.0035` | `$3.50` | `$0.000035` / GB |

Pass `maxTotalChargeUsd` (for example `0.25`) to enforce a hard per-call spend cap.

## Frequently asked questions

### Does this MCP server require a Kleinanzeigen login or cookies?
No. The underlying Apify Actor scrapes public `kleinanzeigen.de` Stellenangebote pages through German residential proxies (`apifyProxyCountry: "DE"`) with no account or cookies required.

### Why does Kleinanzeigen carry different jobs than StepStone or corporate ATS boards?
Corporate ATS boards mainly list white-collar and enterprise roles. Kleinanzeigen is Germany's largest local classifieds marketplace, capturing local SMEs, hospitality, care workers, delivery drivers, trades, and Minijob vacancies that never appear on corporate job portals.

### Can I run this without Node.js?
Yes. Use `python/kleinanzeigen_jobs_mcp.py` with Python >= 3.10 (zero third-party pip packages) or connect directly to the Hosted Apify MCP endpoint over Streamable HTTP.

## Companion resources

- **Apify Actor:** [https://apify.com/benthepythondev/kleinanzeigen-jobs-scraper](https://apify.com/benthepythondev/kleinanzeigen-jobs-scraper)
- **Hosted Apify MCP:** [https://mcp.apify.com/?actors=benthepythondev/kleinanzeigen-jobs-scraper](https://mcp.apify.com/?actors=benthepythondev/kleinanzeigen-jobs-scraper)
- **n8n and Make.com Workflow Templates (MIT):** [https://github.com/benthepythondev00/kleinanzeigen-jobs-scraper-n8n-make-templates](https://github.com/benthepythondev00/kleinanzeigen-jobs-scraper-n8n-make-templates)
- **Copy-paste agent prompts:** [`prompts.md`](./prompts.md)
