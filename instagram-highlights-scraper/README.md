# Instagram Highlights Scraper MCP Wrapper Kit (MIT)

Instagram Highlights Scraper MCP is an open-source, MIT-licensed Model Context Protocol (MCP) stdio wrapper and hosted MCP configuration kit for the [Instagram Highlights Scraper](https://apify.com/benthepythondev/instagram-highlights-scraper) Actor on Apify. It connects Claude Desktop, Claude Code, Cursor, VS Code, Windsurf, Codex CLI, and OpenAI Agents SDK to public Instagram story highlights (every story's image and video URL, timestamp, duration, link stickers, mentions, location, completeness count, and expiry timestamp) without an Instagram login, cookies, or proxy setup.

- **Runtimes:** Zero-dependency Node.js (`>= 18`, `src/server.mjs`) and Python (`>= 3.10`, `python/instagram_highlights_mcp.py`)
- **Apify Actor:** [benthepythondev/instagram-highlights-scraper](https://apify.com/benthepythondev/instagram-highlights-scraper) (Actor ID `sVgWYugZkoUsRuSag`, 185/185 succeeded runs in the last 30 days)
- **Hosted Apify MCP:** `https://mcp.apify.com/?actors=benthepythondev/instagram-highlights-scraper`
- **REST Endpoint:** `POST https://api.apify.com/v2/acts/benthepythondev~instagram-highlights-scraper/run-sync-get-dataset-items?clean=true&format=json`
- **Companion templates:** [n8n and Make.com workflow templates](https://github.com/benthepythondev00/instagram-highlights-scraper-n8n-make-templates)
- **License:** MIT (`LICENSE`)
- **Last verified:** 2026-12-24 (live Apify run `66D2OLoyfMnUDxt1X`, dataset `qdK2NWk7Um6daY3Yy`, `@nasa` highlights)

## Why use this instead of building a custom Instagram highlights scraper?

| Requirement | DIY Highlights Scraper | Instagram Highlights Scraper on Apify |
|---|---|---|
| Login and cookies | Session cookies, account rotation, checkpoint risk | Public logged-out extraction, zero Instagram login or cookies |
| Complete story lists | Silent truncation when story reels return partial items | Every row includes `mediaCount` next to Instagram's `reportedCount` |
| Link stickers and mentions | Raw sticker JSON parsing and redirect unwrapping | Clean top-level `links[]` and `mentions[]` plus per-story arrays |
| Media link expiry | Broken CDN URLs after silent expiration | Explicit `mediaLinksExpireAt` UTC timestamp on every highlight row |
| Pricing predictability | Per-story billing explodes on 50-story highlights | Flat per-highlight pricing ($0.005 Free, $0.00425 Gold+) regardless of story count |

This project is an independent open-source wrapper and is not affiliated with Instagram or Meta.

## What tools does this MCP server provide?

| Tool | Purpose | Key arguments |
|---|---|---|
| `scrape_instagram_highlights` | Fetch public highlights and all nested stories for up to 50 usernames and/or 50 highlight URLs | `usernames`, `highlightUrls`, `maxHighlightsPerUser` (0-10), `maxTotalChargeUsd` |
| `get_instagram_highlight_by_url` | Read specific highlights by URL, share link (`instagram.com/s/...`), or bare ID (including beyond the first 10) | `highlightUrls`, `maxTotalChargeUsd` |
| `extract_highlight_links_and_mentions` | Return deduplicated link sticker targets, mentioned usernames, domain counts, and expiry times | `usernames`, `highlightUrls`, `maxHighlightsPerUser`, `maxTotalChargeUsd` |
| `summarize_profile_highlights` | Aggregate highlight count, story count, video/image split, completeness ratio, top link domains, and top mentions | `usernames`, `highlightUrls`, `maxHighlightsPerUser`, `maxTotalChargeUsd` |

## Quick start (2 minutes)

1. Get your Apify API token from [Apify Console Integrations](https://console.apify.com/settings/integrations) and review the Actor on [Apify Store](https://apify.com/benthepythondev/instagram-highlights-scraper).
2. Clone this repository (no `npm install` or `pip install` needed):

```bash
git clone https://github.com/benthepythondev00/instagram-highlights-scraper-mcp.git
cd instagram-highlights-scraper-mcp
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
    "instagram-highlights-scraper": {
      "command": "node",
      "args": ["/ABSOLUTE/PATH/TO/instagram-highlights-scraper-mcp/src/server.mjs"],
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
claude mcp add instagram-highlights-scraper \
  -e APIFY_TOKEN=YOUR_APIFY_TOKEN \
  -- node "/ABSOLUTE/PATH/TO/instagram-highlights-scraper-mcp/src/server.mjs"
```

Or hosted Apify MCP (Streamable HTTP, no local clone):

```bash
claude mcp add --transport http instagram-highlights-scraper \
  "https://mcp.apify.com/?actors=benthepythondev/instagram-highlights-scraper" \
  --header "Authorization: Bearer YOUR_APIFY_TOKEN"
```

### Cursor (`configs/cursor.mcp.json`) and Windsurf (`configs/windsurf.mcp.json`)

```json
{
  "mcpServers": {
    "instagram-highlights-scraper": {
      "command": "node",
      "args": ["/ABSOLUTE/PATH/TO/instagram-highlights-scraper-mcp/src/server.mjs"],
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
[mcp_servers.instagram-highlights-scraper]
command = "node"
args = ["/ABSOLUTE/PATH/TO/instagram-highlights-scraper-mcp/src/server.mjs"]

[mcp_servers.instagram-highlights-scraper.env]
APIFY_TOKEN = "YOUR_APIFY_TOKEN"
```

### Python runtime alternative

Replace `"command": "node"` and `"src/server.mjs"` with `"command": "python3"` and `"python/instagram_highlights_mcp.py"` in any config above. Both runtimes expose the exact same four MCP tools and JSON-RPC 2.0 interface.

### OpenAI Responses API and Agents SDK

- Hosted MCP JSON payload: `configs/chatgpt-responses-api.json`
- Python Agents SDK stdio script: `configs/openai-agents-sdk.py`
- Ready-to-run prompts: `prompts.md`

## Live sample output (verified 2026-12-24)

Captured from live Apify run `66D2OLoyfMnUDxt1X` (dataset `qdK2NWk7Um6daY3Yy`, input `{"usernames": ["nasa"], "maxHighlightsPerUser": 0}`). Full 2-highlight, 19-story JSON sample is committed in `examples/live-sample-highlights.json`.

Excerpt from highlight `18418674406093901`:

```json
{
  "username": "nasa",
  "fullName": "NASA",
  "userId": "528817151",
  "isVerified": true,
  "highlightId": "18418674406093901",
  "highlightUrl": "https://www.instagram.com/stories/highlights/18418674406093901/",
  "position": 1,
  "latestStoryAt": "2026-12-07T20:46:59+00:00",
  "mediaCount": 8,
  "reportedCount": 8,
  "videoCount": 8,
  "imageCount": 0,
  "links": ["https://nasa.gov/romanfirstimages"],
  "mentions": [],
  "mediaLinksExpireAt": "2026-12-25T23:43:56+00:00",
  "scrapedAt": "2026-12-24T14:49:15.387585+00:00"
}
```

## Apify pay-per-event pricing

Verified from [Instagram Highlights Scraper on Apify](https://apify.com/benthepythondev/instagram-highlights-scraper) on 2026-12-24:

| Apify Plan | Per Highlight (`apify-default-dataset-item`) | Per 1,000 Highlights | Run Start (`apify-actor-start`) |
|---|---|---|---|
| Free | $0.005 | $5.00 | $0.00005 |
| Bronze | $0.00475 | $4.75 | $0.0000475 |
| Silver | $0.0045 | $4.50 | $0.000045 |
| Gold / Platinum / Diamond | $0.00425 | $4.25 | $0.0000425 |

A highlight is one charge whether it contains 3 stories or 100 stories. Private accounts, accounts without highlights, and nonexistent usernames return zero rows and incur zero highlight charges.

## Frequently asked questions

### Does this MCP server require an Instagram account, cookies, or proxies?
No. Authentication uses only your Apify API token (`APIFY_TOKEN`). The Apify Actor reads public highlights the way a logged-out visitor sees them.

### How do I scrape highlights beyond an account's first 10?
Instagram lists the first 10 highlights of a profile to logged-out visitors. For any highlight beyond the first 10, pass its URL (`https://www.instagram.com/stories/highlights/<id>/`), share link (`instagram.com/s/...`), or numeric highlight ID to `get_instagram_highlight_by_url` or `highlightUrls`.

### When do the returned image and video URLs expire?
Instagram CDN links expire automatically. Every row includes `mediaLinksExpireAt` in UTC so your agent or automation can download media before the earliest link expires. For scheduled archiving and Slack/Sheets pipelines without writing code, see the companion [n8n and Make workflow templates](https://github.com/benthepythondev00/instagram-highlights-scraper-n8n-make-templates).
