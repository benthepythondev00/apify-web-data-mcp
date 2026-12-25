# TikTok Profile & User Videos Scraper MCP Wrapper Kit for Apify (MIT)

TikTok Profile & User Videos Scraper MCP is an open-source, MIT-licensed Model Context Protocol (MCP) stdio wrapper and hosted MCP configuration kit for the [TikTok Profile & User Videos Scraper - All Videos, No Login](https://apify.com/benthepythondev/tiktok-profile-videos-scraper) Actor on Apify. It connects Claude Desktop, Claude Code, Cursor, VS Code, Windsurf, Codex CLI, ChatGPT Responses API, and OpenAI Agents SDK to any public TikTok profile's full video and photo post history (34 structured fields per post including `plays`, `likes`, `comments`, `shares`, `saves`, `engagement_rate`, `hashtags`, `music_title`, `has_transcript`, and `postedAfter` incremental date filtering) without a TikTok login, cookies, or proxy pool.

- **Runtimes:** Zero-dependency Node.js (`>= 18`, `src/server.mjs`) and Python (`>= 3.10`, `python/tiktok_profile_videos_apify_mcp.py`)
- **Apify Actor:** [benthepythondev/tiktok-profile-videos-scraper](https://apify.com/benthepythondev/tiktok-profile-videos-scraper) (Actor ID `XjdTdhNmPhRDWfT8W`, 411 total runs)
- **Hosted Apify MCP:** `https://mcp.apify.com/?actors=benthepythondev/tiktok-profile-videos-scraper` (tool `benthepythondev--tiktok-profile-videos-scraper`)
- **REST Endpoint:** `POST https://api.apify.com/v2/acts/benthepythondev~tiktok-profile-videos-scraper/run-sync-get-dataset-items?clean=true&format=json`
- **Companion templates:** [n8n and Make.com workflow templates](https://github.com/benthepythondev00/apify-tiktok-profile-videos-scraper-n8n-make-templates)
- **License:** MIT (`LICENSE`)
- **Author:** [benthepythondev00](https://github.com/benthepythondev00)
- **Last verified:** 2026-12-25 (live Apify run `FUw62moKi2jYRMJrk`, dataset `AaQhcZzQxzOzRFvGP`, 5 `@nasa` posts, 34 fields per row)

## Why use this instead of building a custom TikTok profile scraper?

| Requirement | DIY TikTok Profile Scraper | TikTok Profile & User Videos Scraper on Apify |
|---|---|---|
| Session and anti-bot maintenance | Headless browser, rotating residential proxies, and signature maintenance | Handled inside the Apify Actor runtime; authenticate only with `APIFY_TOKEN` |
| Full history and incremental sync | Custom pagination cursors that re-fetch old videos on every run | Built-in pagination up to `maxResults: 100000` plus `postedAfter` (`YYYY-MM-DD`) early stop for scheduled daily monitoring |
| Video and photo posts | Fragile HTML parsing that drops slideshow photo posts | Returns both `video` and `photo` posts with `image_urls`, `duration_seconds`, `width`, `height`, and `has_transcript` |
| Engagement metrics | Manual math across nested JSON keys | 34 flat fields including `plays`, `likes`, `comments`, `shares`, `saves`, `reposts`, `engagement_rate`, `author_followers`, and `music_title` |
| Cost predictability | Uncapped proxy and compute bills | Pay-per-event pricing ($0.0015 per post on Free, down to $0.001275 on Gold+) with optional `maxTotalChargeUsd` spend cap |

This project is an independent open-source wrapper and is not affiliated with, endorsed by, or sponsored by TikTok or ByteDance. It accesses only public TikTok profile data.

## What tools does this MCP server provide?

All four tools are read-only (`readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: true`).

| Tool | Purpose | Key arguments |
|---|---|---|
| `get_tiktok_profile_videos` | Export all videos and photo posts from one or more public TikTok profiles with all 34 raw fields | `profiles`, `maxResults`, `postedAfter`, `maxTotalChargeUsd` |
| `find_top_profile_videos` | Filter and rank top-performing profile posts by views, engagement rate, post type (`video`/`photo`), ad exclusion, transcript flag, and hashtag | `profiles`, `maxResults`, `postedAfter`, `minPlays`, `minEngagementRate`, `postType`, `excludeAds`, `hasTranscript`, `hashtag`, `maxTotalChargeUsd` |
| `analyze_profile_sounds_and_hashtags` | Aggregate top sounds, hashtags, mentions, and content format mix (`video` vs `photo`, transcript coverage) across fetched posts | `profiles`, `maxResults`, `postedAfter`, `topN`, `maxTotalChargeUsd` |
| `compare_tiktok_profiles` | Compare 2 or more TikTok profiles side-by-side: median/max plays, median engagement rate, average likes/comments/shares/saves, top hashtags, top sounds, and overlap | `profiles` (min 2), `maxResults`, `postedAfter`, `maxTotalChargeUsd` |

## Quick start (2 minutes)

1. Get your Apify API token from [Apify Console Integrations](https://console.apify.com/settings/integrations) and inspect the Actor on [Apify Store](https://apify.com/benthepythondev/tiktok-profile-videos-scraper).
2. Clone this repository (no `npm install` or `pip install` needed):

```bash
git clone https://github.com/benthepythondev00/apify-tiktok-profile-videos-scraper-mcp.git
cd apify-tiktok-profile-videos-scraper-mcp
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
    "apify-tiktok-profile-videos": {
      "url": "https://mcp.apify.com/?actors=benthepythondev/tiktok-profile-videos-scraper",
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
    "apify-tiktok-profile-videos-scraper": {
      "command": "node",
      "args": ["/ABSOLUTE/PATH/TO/apify-tiktok-profile-videos-scraper-mcp/src/server.mjs"],
      "env": {
        "APIFY_TOKEN": "YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

### Claude Code (`configs/claude-code.md`)

```bash
claude mcp add apify-tiktok-profile-videos-scraper \
  -e APIFY_TOKEN=YOUR_APIFY_TOKEN \
  -- node "/ABSOLUTE/PATH/TO/apify-tiktok-profile-videos-scraper-mcp/src/server.mjs"
```

### Cursor (`configs/cursor.mcp.json`) and Windsurf (`configs/windsurf.mcp.json`)

```json
{
  "mcpServers": {
    "apify-tiktok-profile-videos-scraper": {
      "command": "node",
      "args": ["/ABSOLUTE/PATH/TO/apify-tiktok-profile-videos-scraper-mcp/src/server.mjs"],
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
[mcp_servers.apify_tiktok_profile_videos_scraper]
command = "node"
args = ["/ABSOLUTE/PATH/TO/apify-tiktok-profile-videos-scraper-mcp/src/server.mjs"]

[mcp_servers.apify_tiktok_profile_videos_scraper.env]
APIFY_TOKEN = "YOUR_APIFY_TOKEN"
```

### ChatGPT Responses API (`configs/chatgpt-responses-api.json`) and OpenAI Agents SDK (`configs/openai-agents-sdk.py`)

See `configs/chatgpt-responses-api.json` for direct hosted Streamable HTTP access and `configs/openai-agents-sdk.py` for connecting `MCPServerStdio` in Python.

## Live sample output (verified 2026-12-25)

The 5-post dataset from live Apify run `FUw62moKi2jYRMJrk` (dataset `AaQhcZzQxzOzRFvGP`, profile `@nasa`) is committed in `examples/live-sample-videos.json`. Excerpt for video `7722259756647288077`:

```json
{
  "id": "7722259756647288077",
  "url": "https://www.tiktok.com/@nasa/video/7722259756647288077",
  "type": "video",
  "created_at": "2026-12-22T22:32:03",
  "plays": 288700,
  "likes": 44600,
  "comments": 922,
  "shares": 2039,
  "saves": 4481,
  "engagement_rate": 0.1647,
  "duration_seconds": 144,
  "author_username": "nasa",
  "author_nickname": "NASA",
  "author_verified": true,
  "author_followers": 2766796,
  "music_title": "original sound - NASA",
  "has_transcript": true,
  "transcript_language": "eng-US",
  "is_ad": false
}
```

## Apify pay-per-event pricing

Verified from [TikTok Profile & User Videos Scraper on Apify](https://apify.com/benthepythondev/tiktok-profile-videos-scraper) on 2026-12-25:

| Apify Plan | Per Saved Video (`apify-default-dataset-item`) | Per 1,000 Videos | Run Start (`apify-actor-start`, per GB) |
|---|---|---|---|
| Free | $0.0015 | $1.50 | $0.00005 |
| Bronze | $0.001425 | $1.425 | $0.0000475 |
| Silver | $0.00135 | $1.35 | $0.000045 |
| Gold | $0.001275 | $1.275 | $0.0000425 |
| Platinum | $0.001275 | $1.275 | $0.0000425 |
| Diamond | $0.001275 | $1.275 | $0.0000425 |

## Frequently asked questions

### Does this MCP server require a TikTok account, cookies, or proxy?
No. Authentication uses only your Apify API token (`APIFY_TOKEN`).

### Can I monitor a profile daily without re-paying for old videos?
Yes. Pass `postedAfter` in `YYYY-MM-DD` UTC format. The Actor stops reading once it reaches older posts, so scheduled runs only pay for newly published videos.

### Are photo carousel posts included?
Yes. Photo posts are returned with `type: "photo"` and their image URLs in `image_urls`, alongside full engagement counts (`plays`, `likes`, `comments`, `shares`, `saves`).

### Are n8n and Make.com templates available?
Yes. See the companion MIT repository [benthepythondev00/apify-tiktok-profile-videos-scraper-n8n-make-templates](https://github.com/benthepythondev00/apify-tiktok-profile-videos-scraper-n8n-make-templates).
