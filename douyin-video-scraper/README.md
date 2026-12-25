# Douyin Video Scraper & Downloader MCP Wrapper Kit for Apify (MIT)

Douyin Video Scraper MCP is an open-source, MIT-licensed Model Context Protocol (MCP) stdio wrapper and hosted MCP configuration kit for the [Douyin Video Scraper & Downloader 抖音 - No Watermark, No Login](https://apify.com/benthepythondev/douyin-video-scraper) Actor on Apify. It connects Claude Desktop, Claude Code, Cursor, VS Code, Windsurf, Codex CLI, and OpenAI Agents SDK to public Douyin (抖音) videos and photo posts by browser link, `v.douyin.com` short share link, copied app share message, or numeric aweme ID, returning non-expiring no-watermark MP4 links up to 1080p, MP3 audio, captions, hashtags, engagement counts, creator profiles, music metadata, and optional top comments without a Douyin login, cookies, or browser.

- **Runtimes:** Zero-dependency Node.js (`>= 18`, `src/server.mjs`) and Python (`>= 3.10`, `python/douyin_video_scraper_apify_mcp.py`)
- **Apify Actor:** [benthepythondev/douyin-video-scraper](https://apify.com/benthepythondev/douyin-video-scraper) (Actor ID `yyKadnEW3WsjHsDbm`, 1,437 total runs, 18 total users, 1,238/1,239 succeeded with 0 timeouts and 0 aborts in the last 30 days)
- **Hosted Apify MCP:** `https://mcp.apify.com/?actors=benthepythondev/douyin-video-scraper` (tool `benthepythondev--douyin-video-scraper`)
- **REST Endpoint:** `POST https://api.apify.com/v2/acts/benthepythondev~douyin-video-scraper/run-sync-get-dataset-items?clean=true&format=json`
- **Standby Endpoint:** `https://benthepythondev--douyin-video-scraper.apify.actor/`
- **Companion templates:** [n8n and Make.com workflow templates](https://github.com/benthepythondev00/apify-douyin-video-scraper-n8n-make-templates)
- **License:** MIT (`LICENSE`)
- **Author:** [benthepythondev00](https://github.com/benthepythondev00)
- **Last verified:** 2026-12-25 (live Apify run `8WaqIRXdUt01CdcII`, dataset `5RuDuvutISt5NfFct`, 3 live 1080p Douyin videos including `7721926200691641626`)

## Why use this instead of building a custom Douyin video scraper?

| Requirement | DIY Douyin Scraper | Douyin Video Scraper on Apify |
|---|---|---|
| Login, cookies, and browser overhead | Headless Chromium, rotating China proxies, and brittle signature scripts | Direct HTTP extraction inside a 512 MB Apify Actor with no Douyin login, cookies, or browser |
| Expiring Douyin CDN links | Raw signed file URLs expire within about one hour | `videoUrl` is a non-expiring redirect that resolves to a fresh no-watermark H.264 MP4 up to 1080p on every request |
| Short share links and copied messages | Parsers fail on `v.douyin.com` links, `modal_id=` URLs, or full app share text | Accepts browser links, `/note/` photo posts, `iesdouyin.com` share pages, `v.douyin.com` short links, full copied share text, and bare numeric IDs |
| Creator follower counts and comments | Post payloads return 0 for creator followers and omit comments | Optional `includeAuthorDetails` adds cross-platform follower numbers (`mplatformFollowersCount`) and `includeComments` adds 10 to 20 top comments at $0 extra charge |
| Cost control and dead links | Failed batches and private posts burn compute and retries | Explicit status per link (`ok`, `not_found`, `private`, `invalid_link`, `failed`); dead, private, or invalid links cost $0 per post, with optional `maxTotalChargeUsd` cap |

This project is an independent open-source wrapper and is not affiliated with, endorsed by, or sponsored by Douyin or ByteDance Ltd. It reads only public posts.

## What tools does this MCP server provide?

All four tools are read-only (`readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: true`).

| Tool | Purpose | Key arguments |
|---|---|---|
| `download_douyin_videos` | Scrape 1 to 20 public Douyin video URLs, `v.douyin.com` share links, copied share messages, photo `/note/` posts, or numeric IDs with non-expiring no-watermark MP4 (`videoUrl`), `videoQuality`, `audioUrl`, cover, caption, hashtags, statistics, creator profile, music metadata, and all renditions | `videoUrls`, `includeComments`, `includeAuthorDetails`, `maxTotalChargeUsd` |
| `extract_douyin_audio` | Extract standalone MP3 `audioUrl` links and `musicMeta` (title, author, `isOriginal`, duration) alongside captions and hashtags for transcription or trend pipelines | `videoUrls`, `maxTotalChargeUsd` |
| `fetch_douyin_comments_and_creator` | Enrich 1 to 20 Douyin posts with `includeComments: true` (10 to 20 share-page comments with likes, replies, IP province label) and `includeAuthorDetails: true` (`mplatformFollowersCount`, `followingCount`) at $0 extra charge | `videoUrls`, `includeComments`, `includeAuthorDetails`, `maxTotalChargeUsd` |
| `summarize_douyin_videos` | Scrape 1 to 20 Douyin links or IDs and aggregate status counts, `videoQuality` distribution (`1080p`/`720p`/`540p`), total duration, likes (`diggCount`), comments, shares, saves (`collectCount`), top hashtags, and per-creator totals | `videoUrls`, `includeComments`, `includeAuthorDetails`, `maxTotalChargeUsd` |

## Quick start (2 minutes)

1. Get your Apify API token from [Apify Console Integrations](https://console.apify.com/settings/integrations) and inspect the Actor on [Apify Store](https://apify.com/benthepythondev/douyin-video-scraper).
2. Clone this repository (no `npm install` or `pip install` needed):

```bash
git clone https://github.com/benthepythondev00/apify-douyin-video-scraper-mcp.git
cd apify-douyin-video-scraper-mcp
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
    "apify-douyin-video-scraper": {
      "url": "https://mcp.apify.com/?actors=benthepythondev/douyin-video-scraper",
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
    "apify-douyin-video-scraper": {
      "command": "node",
      "args": ["/ABSOLUTE/PATH/TO/apify-douyin-video-scraper-mcp/src/server.mjs"],
      "env": {
        "APIFY_TOKEN": "YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

### Claude Code (`configs/claude-code.md`)

```bash
claude mcp add apify-douyin-video-scraper \
  -e APIFY_TOKEN=YOUR_APIFY_TOKEN \
  -- node "/ABSOLUTE/PATH/TO/apify-douyin-video-scraper-mcp/src/server.mjs"
```

### Cursor (`configs/cursor.mcp.json`) and Windsurf (`configs/windsurf.mcp.json`)

```json
{
  "mcpServers": {
    "apify-douyin-video-scraper": {
      "command": "node",
      "args": ["/ABSOLUTE/PATH/TO/apify-douyin-video-scraper-mcp/src/server.mjs"],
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
[mcp_servers.apify-douyin-video-scraper]
command = "node"
args = ["/ABSOLUTE/PATH/TO/apify-douyin-video-scraper-mcp/src/server.mjs"]

[mcp_servers.apify-douyin-video-scraper.env]
APIFY_TOKEN = "YOUR_APIFY_TOKEN"
```

### ChatGPT Responses API (`configs/chatgpt-responses-api.json`) and OpenAI Agents SDK (`configs/openai-agents-sdk.py`)

See `configs/chatgpt-responses-api.json` for Hosted Apify MCP tool wiring and `configs/openai-agents-sdk.py` for local stdio integration. To run the Python runtime instead of Node.js in any client, replace `command: "node"` and `args` with `command: "python3"` and `args: ["/ABSOLUTE/PATH/TO/apify-douyin-video-scraper-mcp/python/douyin_video_scraper_apify_mcp.py"]`.

## Live sample output (verified 2026-12-25)

The full live dataset from Apify run `8WaqIRXdUt01CdcII` (dataset `5RuDuvutISt5NfFct`) is committed in `examples/live-sample-videos.json`. Excerpt for video `7721926200691641626`:

```json
{
  "status": "ok",
  "statusReason": null,
  "inputUrl": "7721926200691641626",
  "id": "7721926200691641626",
  "url": "https://www.douyin.com/video/7721926200691641626",
  "shareUrl": "https://www.iesdouyin.com/share/video/7721926200691641626/",
  "type": "video",
  "createDate": "2026-12-22T00:57:34+00:00",
  "durationSeconds": 36.851,
  "videoUrl": "https://aweme.snssdk.com/aweme/v1/play/?video_id=v0200fg10000dcksllnog65tf6sgea6g&ratio=1080p&line=0",
  "videoQuality": "1080p",
  "audioUrl": "https://sf3-cdn-tos.douyinstatic.com/obj/ies-music/7721926257352493865.mp3",
  "statistics": {
    "diggCount": 755,
    "commentCount": 131,
    "shareCount": 462,
    "collectCount": 88,
    "downloadCount": 5
  },
  "authorMeta": {
    "id": "2770419726952008",
    "name": "起点新闻",
    "customUsername": "qidianxinwen_",
    "verified": true,
    "mplatformFollowersCount": 6711000,
    "followingCount": 80,
    "region": "CN"
  },
  "scrapedAt": "2026-12-22T02:55:45.388604+00:00"
}
```

## Apify pay-per-event pricing

Verified from [Douyin Video Scraper & Downloader on Apify](https://apify.com/benthepythondev/douyin-video-scraper) on 2026-12-25 (active schedule since 2026-12-17):

| Apify Plan | Run Start (`apify-actor-start`, per GB, min 1) | Per Post (`video`) | Per 1,000 Posts | Optional Comments & Author Details |
|---|---|---|---|---|
| Free | $0.005 | $0.003 | $3.00 | $0 extra |
| Bronze | $0.00475 | $0.00285 | $2.85 | $0 extra |
| Silver | $0.0045 | $0.0027 | $2.70 | $0 extra |
| Gold | $0.00425 | $0.00255 | $2.55 | $0 extra |
| Platinum | $0.00425 | $0.00255 | $2.55 | $0 extra |
| Diamond | $0.00425 | $0.00255 | $2.55 | $0 extra |

Dead, private, deleted, invalid, or failed links return a status row (`not_found`, `private`, `invalid_link`, or `failed`) with `$0` per-post charge. Pass `maxTotalChargeUsd` to cap any single call.

## Frequently asked questions

### Does this MCP server require a Douyin account, cookies, or a browser?
No. All authentication uses your Apify API token (`APIFY_TOKEN`). The underlying Apify Actor reads Douyin's public share endpoints directly with limited permissions.

### Do the returned no-watermark MP4 links expire?
`videoUrl` is a redirect link (`aweme.snssdk.com/aweme/v1/play/...`) that resolves to a fresh H.264 MP4 file each time it is opened, without needing cookies or custom headers. `coverUrl` is signed by Douyin and expires after roughly two weeks.

### What input formats does `videoUrls` accept?
You can pass `douyin.com/video/...`, `douyin.com/note/...` photo posts, URLs containing `modal_id=...`, `iesdouyin.com/share/video/...` share pages, `v.douyin.com/...` short app links, the entire copied share message from the Douyin app, or bare numeric aweme IDs. Up to 20 entries per MCP call.

### Are there n8n and Make.com templates for the same Actor?
Yes. See the companion MIT-licensed workflow kit: [benthepythondev00/apify-douyin-video-scraper-n8n-make-templates](https://github.com/benthepythondev00/apify-douyin-video-scraper-n8n-make-templates).
