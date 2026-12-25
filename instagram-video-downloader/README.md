# Instagram Video Downloader MCP Wrapper Kit for Apify (MIT)

Instagram Video Downloader MCP is an open-source, MIT-licensed Model Context Protocol (MCP) stdio wrapper and hosted MCP configuration kit for the [Instagram Video Downloader - Reels & Posts, No Login](https://apify.com/benthepythondev/instagram-video-downloader) Actor on Apify. It connects Claude Desktop, Claude Code, Cursor, VS Code, Windsurf, Codex CLI, and OpenAI Agents SDK to public Instagram reels, video posts, `/tv/` videos, carousels, and creator feeds, returning MP4 files with sound, up to 1080p quality renditions, M4A/MP3 extracted audio, thumbnails, captions, and permanent non-expiring stored links (`savedUrl`) without an Instagram login, cookies, or browser.

- **Runtimes:** Zero-dependency Node.js (`>= 18`, `src/server.mjs`) and Python (`>= 3.10`, `python/instagram_video_downloader_apify_mcp.py`)
- **Apify Actor:** [benthepythondev/instagram-video-downloader](https://apify.com/benthepythondev/instagram-video-downloader) (Actor ID `6ctnbRD8SPOo39oaN`, 1,646 total runs, 47 total users, 1,046/1,048 succeeded with 0 failures and 0 timeouts in the last 30 days)
- **Hosted Apify MCP:** `https://mcp.apify.com/?actors=benthepythondev/instagram-video-downloader` (tool `benthepythondev--instagram-video-downloader`)
- **REST Endpoint:** `POST https://api.apify.com/v2/acts/benthepythondev~instagram-video-downloader/run-sync-get-dataset-items?clean=true&format=json`
- **Standby GET Endpoint:** `https://benthepythondev--instagram-video-downloader.apify.actor/?url=<reel-url>&saveFiles=true`
- **Companion templates:** [n8n and Make.com workflow templates](https://github.com/benthepythondev00/apify-instagram-video-downloader-n8n-make-templates)
- **License:** MIT (`LICENSE`)
- **Author:** [benthepythondev00](https://github.com/benthepythondev00)
- **Last verified:** 2026-12-25 (live Apify run `fJT88DwzNczgTqNTh`, build `1.0.36`, dataset `tV2uAB25pB2zecfpK`, TED Talks reel `DeC12b5uha9` with 8 quality renditions up to 1080p and permanent `savedUrl`)

## Why use this instead of building a custom Instagram video downloader?

| Requirement | DIY Instagram Downloader | Instagram Video Downloader on Apify |
|---|---|---|
| Login, cookies, and browser overhead | Session cookies, residential proxies, or brittle headless browsers | Direct HTTP extraction inside the 512 MB Apify Actor with no Instagram login or cookies |
| Expiring Instagram CDN links | Raw `scontent` MP4 links expire after 32 to 36 hours (`expiresAt`) | `storeFiles: true` (default in batch runs) copies MP4s, cover thumbnails, carousel slides, and extracted audio into Apify key-value store as permanent `savedUrl` links |
| Multiple qualities and audio extraction | Single progressive stream with no rendition table or ffmpeg step | Returns progressive MP4 with sound (`videoUrl`), standalone `audioUrl`, up to 8 DASH renditions (`1080p` down to `240p` in `videos[].qualities`), plus optional `m4a` or `mp3` extraction |
| Carousels and status transparency | Silent empty outputs on photos, private posts, or deleted links | Every input returns an explicit status row (`ok`, `not_video`, `not_found`, `invalid_link`, `failed`); carousels split into `videos[]` and `slides[]` and are charged once per post |
| Cost control | Uncapped proxy bandwidth and retry bills | Transparent pay-per-event pricing ($0.005/post with video + $0.005 run start on Free, $0.00425 on Gold+; $0 per post for private/photo/failed links) with optional `maxTotalChargeUsd` cap |

This project is an independent open-source wrapper and is not affiliated with, endorsed by, or sponsored by Instagram or Meta Platforms, Inc. It reads only public posts and creator feeds. Stories are not supported.

## What tools does this MCP server provide?

All four tools are read-only (`readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`, `openWorldHint: true`).

| Tool | Purpose | Key arguments |
|---|---|---|
| `download_instagram_videos` | Download 1-50 public Instagram reel, post, or `/tv/` links (or bare shortcodes) with full MP4, quality renditions, audio, carousel slides, and permanent `savedUrl` | `postUrls`, `storeFiles`, `audioFormat`, `createZip`, `maxTotalChargeUsd` |
| `download_creator_reels` | Fetch and download the newest public posts and reels from 1-50 creator usernames or profile URLs | `usernames`, `maxPostsPerProfile`, `postedWithinDays`, `storeFiles`, `audioFormat`, `createZip`, `maxTotalChargeUsd` |
| `extract_instagram_audio` | Extract and store standalone `m4a` (AAC copy) or `mp3` (ffmpeg transcoded) audio tracks for transcription or editing pipelines | `postUrls` or `usernames`, `audioFormat` (`m4a` / `mp3`), `maxPostsPerProfile`, `postedWithinDays`, `maxTotalChargeUsd` |
| `summarize_instagram_videos` | Download from `postUrls`, `usernames`, or an upstream `datasetId` and compute status counts, per-creator totals, duration, likes, comments, best quality distribution, and stored megabytes | `postUrls`, `usernames`, `datasetId`, `maxPostsPerProfile`, `postedWithinDays`, `storeFiles`, `audioFormat`, `createZip`, `maxTotalChargeUsd` |

## Quick start (2 minutes)

1. Get your Apify API token from [Apify Console Integrations](https://console.apify.com/settings/integrations) and inspect the Actor on [Apify Store](https://apify.com/benthepythondev/instagram-video-downloader).
2. Clone this repository (no `npm install` or `pip install` needed):

```bash
git clone https://github.com/benthepythondev00/apify-instagram-video-downloader-mcp.git
cd apify-instagram-video-downloader-mcp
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
    "apify-instagram-video-downloader": {
      "url": "https://mcp.apify.com/?actors=benthepythondev/instagram-video-downloader",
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
    "apify-instagram-video-downloader": {
      "command": "node",
      "args": ["/ABSOLUTE/PATH/TO/apify-instagram-video-downloader-mcp/src/server.mjs"],
      "env": {
        "APIFY_TOKEN": "YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

### Claude Code (`configs/claude-code.md`)

```bash
claude mcp add apify-instagram-video-downloader \
  -e APIFY_TOKEN=YOUR_APIFY_TOKEN \
  -- node "/ABSOLUTE/PATH/TO/apify-instagram-video-downloader-mcp/src/server.mjs"
```

### Cursor (`configs/cursor.mcp.json`) and Windsurf (`configs/windsurf.mcp.json`)

```json
{
  "mcpServers": {
    "apify-instagram-video-downloader": {
      "command": "node",
      "args": ["/ABSOLUTE/PATH/TO/apify-instagram-video-downloader-mcp/src/server.mjs"],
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
[mcp_servers.apify-instagram-video-downloader]
command = "node"
args = ["/ABSOLUTE/PATH/TO/apify-instagram-video-downloader-mcp/src/server.mjs"]

[mcp_servers.apify-instagram-video-downloader.env]
APIFY_TOKEN = "YOUR_APIFY_TOKEN"
```

### Python runtime alternative

Replace `"command": "node"` and `"src/server.mjs"` with `"command": "python3"` and `"python/instagram_video_downloader_apify_mcp.py"` in any config above. Both runtimes expose the exact same four MCP tools and JSON-RPC 2.0 interface.

### OpenAI Responses API and Agents SDK

- Remote MCP config: `configs/chatgpt-responses-api.json`
- Python Agents SDK stdio script: `configs/openai-agents-sdk.py`
- Ready-to-run prompts: `prompts.md`

## Live sample output (verified 2026-12-25)

The full live JSON dataset from Apify run `fJT88DwzNczgTqNTh` (build `1.0.36`, dataset `tV2uAB25pB2zecfpK`, key-value store `WNGfYxdeMVKEIFP4G`) is committed in `examples/live-sample-videos.json`. Request payload:

```json
{
  "postUrls": ["https://www.instagram.com/reel/DeC12b5uha9/"],
  "storeFiles": true
}
```

Excerpt from reel `DeC12b5uha9`:

```json
{
  "status": "ok",
  "statusReason": null,
  "error": null,
  "shortCode": "DeC12b5uha9",
  "postUrl": "https://www.instagram.com/reel/DeC12b5uha9/",
  "postType": "reel",
  "ownerUsername": "ted",
  "ownerFullName": "TED Talks",
  "isVerified": true,
  "takenAt": "2026-10-03T19:45:06+00:00",
  "likes": 37453,
  "comments": 306,
  "videoCount": 1,
  "durationSeconds": 45.21,
  "expiresAt": "2026-12-26T13:36:31+00:00",
  "savedUrl": "https://api.apify.com/v2/key-value-stores/WNGfYxdeMVKEIFP4G/records/DeC12b5uha9.mp4?signature=1C4poqCMkUJsywW2T5rzv",
  "savedThumbnailUrl": "https://api.apify.com/v2/key-value-stores/WNGfYxdeMVKEIFP4G/records/DeC12b5uha9_cover.jpg?signature=NLwnJDLtadmwkQ9lzAJY",
  "storedMegabytes": 7,
  "scrapedAt": "2026-12-25T05:12:47.854610+00:00"
}
```

The `videos[0].qualities` array in `examples/live-sample-videos.json` contains all 8 DASH renditions returned for this reel: `1080p` (5,628,887 bytes), `720p` (4,075,569 bytes), `640p`, `540p`, `480p`, `360p`, `270p`, and `240p`, alongside the stored 6,415,629-byte progressive MP4 with sound (`savedUrl`).

## Apify pay-per-event pricing

Verified from [Instagram Video Downloader on Apify](https://apify.com/benthepythondev/instagram-video-downloader) on 2026-12-25 (active schedule since 2026-12-23):

| Apify Plan | Run Start (`apify-actor-start`, per GB, min 1) | Per Post with Video (`video`) | Per 1,000 Posts with Video | Per Stored Video Megabyte (`stored-megabyte`, only with `storeFiles`) |
|---|---|---|---|---|
| Free | $0.005 | $0.005 | $5.00 | $0.0004 |
| Bronze | $0.00475 | $0.00475 | $4.75 | $0.00038 |
| Silver | $0.0045 | $0.0045 | $4.50 | $0.00036 |
| Gold | $0.00425 | $0.00425 | $4.25 | $0.00034 |
| Platinum | $0.00425 | $0.00425 | $4.25 | $0.00034 |
| Diamond | $0.00425 | $0.00425 | $4.25 | $0.00034 |

Private, deleted, photo-only (`not_video`), invalid, or failed links return a status row with `$0` per-post video charge. Covers, carousel slide images, extracted audio files, and `instagram-videos.zip` incur no extra megabyte storage event beyond the stored video megabytes.

## Frequently asked questions

### Does this MCP server require an Instagram login or cookies?
No. Authentication uses only your Apify API token (`APIFY_TOKEN`). The Apify Actor reads public Instagram reels, posts, `/tv/` videos, and creator feeds directly with no login or cookies. Private posts and stories are not supported.

### Why does `storeFiles: true` matter for downstream automations?
Instagram CDN video links (`videoUrl`) expire after roughly 32 to 36 hours (shown in `expiresAt`). With `storeFiles: true`, the Actor copies the MP4 with sound, cover thumbnail, carousel slides, and optional extracted audio into Apify key-value store and returns permanent `savedUrl` links.

### How do I cap Apify spend per MCP tool call?
Pass `maxTotalChargeUsd` (for example `0.10`) on any tool call. The wrapper forwards it as the `maxTotalChargeUsd` query parameter on the Apify synchronous run endpoint.
