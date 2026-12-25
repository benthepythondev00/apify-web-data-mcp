# StepStone Scraper MCP Server (MIT, Zero-Dependency Node.js + Python)

**Last updated:** 2026-12-25 | **Author:** [benthepythondev00](https://github.com/benthepythondev00) | **License:** MIT

StepStone Scraper MCP is an open-source Model Context Protocol (MCP) wrapper for **[StepStone Scraper - Europe Jobs Data](https://apify.com/benthepythondev/stepstone-scraper)** on Apify (`benthepythondev/stepstone-scraper`, Actor ID `sKUkMFBAsBpkqo97z`). It lets AI assistants such as Claude Desktop, Claude Code, Cursor, VS Code, Windsurf, Codex CLI, and OpenAI Agents search public StepStone job listings across Germany (`stepstone.de`), the United Kingdom (`stepstone.co.uk`), Austria (`stepstone.at`), Belgium (`stepstone.be`), and the Netherlands (`stepstone.nl`) without login or cookies, returning job title, hiring company, location, posted date, work-from-home flag, salary where shown, company logo, and direct listing URL.

## Quick start: how do I connect this MCP server?

You can connect either via the **Hosted Apify MCP** endpoint (Streamable HTTP, no local install) or by running this **MIT stdio wrapper** locally with Node.js >= 18 or Python >= 3.10. Both options require an Apify API token from [console.apify.com/settings/integrations](https://console.apify.com/settings/integrations).

### Option 1: Hosted Apify MCP (Streamable HTTP)

Point any MCP client that supports Streamable HTTP at:

```text
https://mcp.apify.com/?actors=benthepythondev/stepstone-scraper
```

For Claude Code:

```bash
claude mcp add --transport http stepstone-scraper \
  "https://mcp.apify.com/?actors=benthepythondev/stepstone-scraper" \
  --header "Authorization: Bearer $APIFY_TOKEN"
```

### Option 2: Local MIT stdio wrapper (Node.js or Python, zero npm/pip packages)

```bash
git clone https://github.com/benthepythondev00/stepstone-scraper-mcp.git
cd stepstone-scraper-mcp
export APIFY_TOKEN="your_apify_token_here"

# Verify offline tests (Node.js + Python)
node --test tests/test_wrapper.mjs
python3 -m unittest discover -s tests -p "test_*.py" -v
```

Add to **Claude Desktop** (`claude_desktop_config.json`), **Cursor** (`.cursor/mcp.json`), or **Windsurf**:

```json
{
  "mcpServers": {
    "stepstone-scraper": {
      "command": "node",
      "args": ["/ABSOLUTE/PATH/TO/stepstone-scraper-mcp/src/server.mjs"],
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

Every tool is annotated read-only (`readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: true`) and calls `POST https://api.apify.com/v2/acts/benthepythondev~stepstone-scraper/run-sync-get-dataset-items`.

| Tool | Purpose | Key Parameters |
|---|---|---|
| `search_stepstone_jobs` | Search StepStone by keyword, optional city/region, and country domain | `keyword`, `location`, `domain`, `maxResults`, `maxTotalChargeUsd` |
| `scrape_stepstone_search_urls` | Scrape 1 to 20 pasted browser-filtered StepStone search URLs | `searchUrls`, `maxResults`, `maxTotalChargeUsd` |
| `find_remote_or_salary_jobs` | Search and filter listings by work-from-home flag, disclosed salary, company, or location | `keyword`, `location`, `domain`, `requireWorkFromHome`, `requireSalary`, `companyContains`, `locationContains` |
| `summarize_stepstone_market` | Aggregate hiring companies, locations, work-from-home share, salary disclosure share, and domains | `keyword`, `location`, `domain`, `searchUrls`, `maxResults` |

## Which StepStone countries and domains are supported?

| Country | Domain value | Example search URL |
|---|---|---|
| Germany | `www.stepstone.de` | `https://www.stepstone.de/jobs/data-engineer/in-Berlin` |
| United Kingdom | `www.stepstone.co.uk` | `https://www.stepstone.co.uk/jobs/data-engineer` |
| Austria | `www.stepstone.at` | `https://www.stepstone.at/jobs/data-engineer/in-Wien` |
| Belgium | `www.stepstone.be` | `https://www.stepstone.be/jobs/data-engineer` |
| Netherlands | `www.stepstone.nl` | `https://www.stepstone.nl/jobs/data-engineer` |

## What does live sample output look like?

The file [`examples/live-sample-jobs.json`](./examples/live-sample-jobs.json) contains unmodified rows returned by Apify run `a4kmFhTooMZCEjGbk` (executed `2026-12-18T12:57:54Z` against `https://www.stepstone.de/jobs/data-engineer/in-Berlin`):

```json
[
  {
    "job_id": "14676032",
    "title": "Data Engineer (f/m/x)",
    "company": "NETCONOMY GmbH",
    "location": "Berlin, Dortmund, Graz",
    "url": "https://www.stepstone.de/stellenangebote--Data-Engineer-f-m-x-Berlin-Dortmund-Graz-NETCONOMY-GmbH--14676032-inline.html",
    "posted": "vor 1 Tag",
    "work_from_home": false,
    "salary": null,
    "company_logo": null,
    "search": "https://www.stepstone.de/jobs/data-engineer/in-Berlin"
  },
  {
    "job_id": "14912195",
    "title": "Senior Data Engineer (w/m/d) - Berlin",
    "company": "Arsipa GmbH",
    "location": "Berlin",
    "url": "https://www.stepstone.de/stellenangebote--Senior-Data-Engineer-w-m-d-Berlin-Berlin-Arsipa-GmbH--14912195-inline.html",
    "posted": "vor 2 Tagen",
    "work_from_home": false,
    "salary": null,
    "company_logo": null,
    "search": "https://www.stepstone.de/jobs/data-engineer/in-Berlin"
  }
]
```

## How is StepStone Scraper priced on Apify?

Pricing is **Pay per Event (PPE)** on the [Apify Store page](https://apify.com/benthepythondev/stepstone-scraper) (verified `2026-12-25`). Pass `maxTotalChargeUsd` to any tool to enforce a hard per-call budget cap.

| Apify Plan Tier | Price per Job (`apify-default-dataset-item`) | Cost per 1,000 Jobs | Actor Start (`apify-actor-start`) |
|---|---|---|---|
| Free | `$0.003` | `$3.00` | `$0.00005` / GB |
| Bronze / Starter | `$0.0027` | `$2.70` | `$0.000045` / GB |
| Silver / Scale | `$0.00255` | `$2.55` | `$0.0000425` / GB |
| Gold / Business+ | `$0.0024` | `$2.40` | `$0.00004` / GB |

## Frequently asked questions

### Does this wrapper require a StepStone account or browser automation?
No. The underlying Apify Actor fetches public server-rendered StepStone search pages directly with no StepStone login or cookies required.

### What happens if a search returns zero matching jobs?
The Actor exits cleanly with a single `{ "status": "no_results" }` row so automated agents can distinguish an empty search from a failed run. This MCP wrapper filters out `no_results` sentinel rows and returns `totalJobs: 0`.

### Are companion n8n and Make.com templates available?
Yes. Importable n8n workflows and Make.com blueprints for the same Apify Actor live in [`benthepythondev00/stepstone-scraper-n8n-make-templates`](https://github.com/benthepythondev00/stepstone-scraper-n8n-make-templates).

### What are the legal and compliance boundaries?
This kit extracts publicly available StepStone job listings via Apify. Users are responsible for complying with StepStone's terms of use and applicable regulations (including GDPR when handling personal data).

## Companion resources

- **Apify Actor:** [https://apify.com/benthepythondev/stepstone-scraper](https://apify.com/benthepythondev/stepstone-scraper)
- **Hosted Apify MCP:** [https://mcp.apify.com/?actors=benthepythondev/stepstone-scraper](https://mcp.apify.com/?actors=benthepythondev/stepstone-scraper)
- **n8n & Make.com Templates:** [https://github.com/benthepythondev00/stepstone-scraper-n8n-make-templates](https://github.com/benthepythondev00/stepstone-scraper-n8n-make-templates)
- **Example prompts:** [`prompts.md`](./prompts.md)
- **Machine-readable metadata:** [`server.json`](./server.json), [`glama.json`](./glama.json), [`schema.jsonld`](./schema.jsonld), [`llms.txt`](./llms.txt)
