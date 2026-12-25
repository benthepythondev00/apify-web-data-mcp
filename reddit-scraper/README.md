# Reddit Scraper MCP Wrapper Kit for Apify (MIT)

Reddit Scraper MCP is an open-source, MIT-licensed Model Context Protocol (MCP) stdio wrapper and hosted MCP configuration kit for the [Reddit Scraper: Posts & Full Comment Threads, Excel Rows, MCP](https://apify.com/benthepythondev/reddit-scraper) Actor on Apify. It connects Claude Desktop, Claude Code, Cursor, VS Code, Windsurf, Codex CLI, and OpenAI Agents SDK to public Reddit posts, nested comment threads, Excel-ready comment rows (`depth` and `path`), strict keyword searches, and `onlyNew` RSS-replacement watches without a Reddit login, OAuth app, or API key.

- **Runtimes:** Zero-dependency Node.js (`>= 18`, `src/server.mjs`) and Python (`>= 3.10`, `python/reddit_scraper_apify_mcp.py`)
- **Apify Actor:** [benthepythondev/reddit-scraper](https://apify.com/benthepythondev/reddit-scraper) (Actor ID `lqOcm2Bgsg4LGNATd`, 36,559 total runs, 247 total users, 794/804 succeeded in the last 30 days, 5.0/5 rating)
- **Hosted Apify MCP:** `https://mcp.apify.com/?actors=benthepythondev/reddit-scraper` (tool `benthepythondev--reddit-scraper`)
- **REST Endpoint:** `POST https://api.apify.com/v2/acts/benthepythondev~reddit-scraper/run-sync-get-dataset-items?clean=true&format=json`
- **Companion templates:** [n8n and Make.com workflow templates](https://github.com/benthepythondev00/apify-reddit-scraper-n8n-make-templates)
- **License:** MIT (`LICENSE`)
- **Author:** [benthepythondev00](https://github.com/benthepythondev00)
- **Last verified:** 2026-12-25 (live Apify run `0pTt9Z2mvWaphXA6V`, dataset `q2ZkqA9wWD4P3YXYn`, 3 `r/webdev` posts, 33 fields per row)

## Why use this instead of a custom Reddit scraper or PRAW script?

| Requirement | DIY PRAW / Reddit Script | Reddit Scraper on Apify |
|---|---|---|
| Reddit OAuth and RSS closure | Requires registered Reddit OAuth credentials; public RSS feeds ended Nov 13, 2026 | Zero Reddit credentials needed; authenticate only with `APIFY_TOKEN` |
| Comment threading and Excel rows | Manual recursive parsing of `morechildren` stubs and nested JSON | `expandMoreComments: true` by default, plus `commentRows: true` for one spreadsheet row per comment with `depth`, `path`, and `indented_body` |
| Keyword search noise | Reddit search returns loose partial matches | `strictMatch: true` drops posts missing any query word before billing |
| Subreddit and search caps | Single listing stops at ~950 posts (subreddit) or ~240 (search) | `deepScrape: true` merges multiple sorts and time ranges past single-list caps |
| Cost control | Uncapped proxy and compute bills | Transparent pay-per-event pricing ($0.003/row on Free, down to $0.0024/row on Gold+) with optional `maxTotalChargeUsd` spend cap |

This project is an independent open-source wrapper and is not affiliated with, endorsed by, or sponsored by Reddit, Inc. It accesses only public Reddit content.

## What tools does this MCP server provide?

All four tools are read-only (`readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: true`).

| Tool | Purpose | Key arguments |
|---|---|---|
| `scrape_subreddit_posts` | Fetch public subreddit posts with optional full comment threads, `commentRows`, `deepScrape`, `sinceDate`, and `onlyNew` RSS-replacement watches | `subreddit`, `sort`, `timeFilter`, `maxPosts`, `includeComments`, `commentRows`, `expandMoreComments`, `maxComments`, `deepScrape`, `onlyNew`, `watchName`, `sinceDate`, `outputFormat`, `maxTotalChargeUsd` |
| `get_reddit_post_thread` | Fetch a single public Reddit post URL with its full comment thread as nested JSON or Excel-ready flat rows | `postUrl`, `maxComments`, `commentRows`, `expandMoreComments`, `outputFormat`, `includeImages`, `maxTotalChargeUsd` |
| `search_reddit_posts` | Search public Reddit posts globally or within one subreddit with optional `strictMatch: true` and `onlyNew` monitoring | `searchQuery`, `searchSubreddit`, `sort`, `timeFilter`, `maxPosts`, `strictMatch`, `deepScrape`, `onlyNew`, `watchName`, `outputFormat`, `maxTotalChargeUsd` |
| `summarize_reddit_discussion` | Aggregate subreddit or search posts into author counts, total and average score, total comments, flair counts, domain breakdown, newest `created_utc`, and top 5 posts | `subreddit`, `searchQuery`, `searchSubreddit`, `sort`, `timeFilter`, `maxPosts`, `strictMatch`, `maxTotalChargeUsd` |

## Quick start (2 minutes)

1. Get your Apify API token from [Apify Console Integrations](https://console.apify.com/settings/integrations) and review the Actor on [Apify Store](https://apify.com/benthepythondev/reddit-scraper).
2. Clone this repository (no `npm install` or `pip install` needed):

```bash
git clone https://github.com/benthepythondev00/apify-reddit-scraper-mcp.git
cd apify-reddit-scraper-mcp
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
    "apify-reddit-scraper": {
      "url": "https://mcp.apify.com/?actors=benthepythondev/reddit-scraper",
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
    "apify-reddit-scraper": {
      "command": "node",
      "args": ["/ABSOLUTE/PATH/TO/apify-reddit-scraper-mcp/src/server.mjs"],
      "env": {
        "APIFY_TOKEN": "YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

### Claude Code (`configs/claude-code.md`)

```bash
claude mcp add apify-reddit-scraper \
  -e APIFY_TOKEN=YOUR_APIFY_TOKEN \
  -- node "/ABSOLUTE/PATH/TO/apify-reddit-scraper-mcp/src/server.mjs"
```

### Cursor (`configs/cursor.mcp.json`) and Windsurf (`configs/windsurf.mcp.json`)

```json
{
  "mcpServers": {
    "apify-reddit-scraper": {
      "command": "node",
      "args": ["/ABSOLUTE/PATH/TO/apify-reddit-scraper-mcp/src/server.mjs"],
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
[mcp_servers.apify-reddit-scraper]
command = "node"
args = ["/ABSOLUTE/PATH/TO/apify-reddit-scraper-mcp/src/server.mjs"]

[mcp_servers.apify-reddit-scraper.env]
APIFY_TOKEN = "YOUR_APIFY_TOKEN"
```

### ChatGPT Responses API (`configs/chatgpt-responses-api.json`) and OpenAI Agents SDK (`configs/openai-agents-sdk.py`)

See `configs/chatgpt-responses-api.json` for a direct Streamable HTTP MCP tool definition and `configs/openai-agents-sdk.py` for connecting the local stdio wrapper to `MCPServerStdio`.

## Live sample output (verified 2026-12-25)

The full 3-post JSON dataset from Apify run `0pTt9Z2mvWaphXA6V` (dataset `q2ZkqA9wWD4P3YXYn`) is committed in `examples/live-sample-posts.json`. Excerpt for post `1ymituu`:

```json
{
  "id": "1ymituu",
  "title": "Upcoming Critical PHP Security Release",
  "url": "https://www.php.net/index.php#2026-12-16-1",
  "permalink": "https://www.reddit.com/r/webdev/comments/1ymituu/upcoming_critical_php_security_release/",
  "author": "ThinkBig_Brain",
  "subreddit": "webdev",
  "score": 300,
  "upvote_ratio": 0.9807692307692307,
  "num_comments": 61,
  "domain": "php.net",
  "created_utc": "2026-12-16T19:50:18",
  "word_count": 81,
  "token_count": 107,
  "content_format": "markdown",
  "pubDate": "Wed, 16 Dec 2026 19:50:18 GMT"
}
```

## Apify pay-per-event pricing

Verified from [Reddit Scraper on Apify](https://apify.com/benthepythondev/reddit-scraper) on 2026-12-25:

| Apify Plan | Per Saved Row (`apify-default-dataset-item`) | Per 1,000 Rows | Run Start (`apify-actor-start`, per GB) |
|---|---|---|---|
| Free | $0.003 | $3.00 | $0.005 |
| Bronze | $0.0027 | $2.70 | $0.0045 |
| Silver | $0.00255 | $2.55 | $0.00425 |
| Gold | $0.0024 | $2.40 | $0.004 |
| Platinum | $0.0024 | $2.40 | $0.004 |
| Diamond | $0.0024 | $2.40 | $0.004 |

## Frequently asked questions

### Does this MCP wrapper require a Reddit account or OAuth app?
No. All authentication uses your Apify API token (`APIFY_TOKEN`).

### How do I get one Excel row per comment instead of nested JSON?
Pass `commentRows: true` (with `includeComments: true` on `scrape_subreddit_posts`, or on `get_reddit_post_thread`). Every comment and nested reply is returned as its own dataset row with `depth`, `path`, `parent_id`, and `indented_body`.

### How do I replace a discontinued Reddit RSS feed?
Call `scrape_subreddit_posts` or `search_reddit_posts` with `onlyNew: true` and a stable `watchName` on a schedule. Each run returns only posts not seen by earlier runs of that watch.

### Where can I find n8n workflows and Make.com blueprints?
See the companion MIT repository: [benthepythondev00/apify-reddit-scraper-n8n-make-templates](https://github.com/benthepythondev00/apify-reddit-scraper-n8n-make-templates).
