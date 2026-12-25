# Instagram Reel Transcript Scraper MCP Wrapper Kit for Apify (MIT)

Instagram Reel Transcript Scraper MCP is an open-source, MIT-licensed Model Context Protocol (MCP) stdio wrapper and hosted MCP configuration kit for the [Instagram Reel Transcript Scraper - Speech to Text, No Login](https://apify.com/benthepythondev/instagram-reel-transcript-scraper) Actor on Apify. It turns public Instagram reels into text with timed segments, detected language and length, plus caption, date, likes and comments, one row per reel, without an Instagram login or cookies. It connects Claude Desktop, Claude Code, Cursor, VS Code, Windsurf, Codex CLI, and OpenAI Agents SDK to that Actor and can also export SRT and WebVTT subtitles derived from the returned segments.

- **Runtimes:** Zero-dependency Node.js (`>= 18`, `src/server.mjs`) and Python (`>= 3.10`, `python/instagram_reel_transcript_scraper_apify_mcp.py`)
- **Apify Actor:** [benthepythondev/instagram-reel-transcript-scraper](https://apify.com/benthepythondev/instagram-reel-transcript-scraper) (Actor ID `qiRSgFARJPgPmjnr0`, 315 total runs, 8 total users, 22 builds, 24 public runs in the last 30 days: 20 succeeded, 4 failed, 0 timed out and 0 aborted, read 2026-12-25)
- **Hosted Apify MCP:** `https://mcp.apify.com/?actors=benthepythondev/instagram-reel-transcript-scraper` (tool `benthepythondev--instagram-reel-transcript-scraper`)
- **REST Endpoint:** `POST https://api.apify.com/v2/acts/benthepythondev~instagram-reel-transcript-scraper/run-sync-get-dataset-items?clean=true&format=json`
- **Companion templates:** [n8n and Make.com workflow templates](https://github.com/benthepythondev00/apify-instagram-reel-transcript-scraper-n8n-make-templates)
- **License:** MIT (`LICENSE`)
- **Author:** [benthepythondev00](https://github.com/benthepythondev00)
- **Last verified:** 2026-12-25 (live Apify run `LuF3hLnNCQ7EjOqkD`, build `1.0.22`, dataset `MopDJW0euJOlp6Jvw`, key-value store `JTlvX47sfhZ6sM7ej`, HTTP 201 in 12.7 seconds, reel `DeCPVhERA8e` transcribed in 11 segments with language `en`, charged events `apify-actor-start` 1 and `transcript-minute` 1)

## What is Instagram Reel Transcript Scraper?

Instagram shows a visitor who is not logged in no subtitles, so this Actor listens to the sound. Instagram serves a reel's sound as a separate audio-only stream of a few hundred kilobytes. The Actor fetches that stream instead of the video file and reads it with a Whisper speech model built into the Actor, so nothing is sent to a third-party speech service and no speech key is needed. Paste reel links or usernames and get one row per reel with `transcript`, timed `segments`, `language`, `languageProbability`, `durationSeconds`, and the reel's `caption`, `takenAt`, `likes` and `comments`. A reel in which nobody speaks comes back with the reason in `status` and `statusReason` instead of a made-up text.

This project is an independent open-source wrapper and is not affiliated with, endorsed by, or sponsored by Instagram or Meta Platforms, Inc. It reads only public reels and video posts. Stories and private accounts are not supported.

## Why use this instead of building a custom Instagram transcriber?

| Requirement | DIY Instagram transcriber | Instagram Reel Transcript Scraper on Apify |
|---|---|---|
| Login, cookies, and scraping setup | Session cookies, rotating proxies, or brittle headless browsers | Direct HTTP extraction inside the Actor with no Instagram login or cookies |
| Speech to text | Host a Whisper model or pay a third-party speech API and manage its key | Whisper speech model runs inside the Actor with no third-party speech service or key |
| Bandwidth and cost | Download full video files before extracting audio | Fetches the reel's audio-only stream (a few hundred kilobytes) from its DASH manifest |
| Silent, private, or missing reels | Silent empty output or a failed run you still pay for | Every input gets a row with explicit `status` and `statusReason`; rows without a transcript are not charged |
| Language accuracy | Detect per clip with no override | Detects per reel and accepts a two-letter `language` override for reels that open with music or noise |
| Automation surfaces | Custom scripts and glue | REST sync and async endpoints, `webhookUrl` finish call, hosted MCP, this MIT wrapper, and n8n/Make templates |
| Price granularity | GPU seconds or API tokens plus retries | Only started minutes of reels that were actually transcribed (`$0.006` per minute on Free, `$0.0051` on Gold) |

## What tools does this MCP server provide?

All four tools are read-only (`readOnlyHint: true`, `destructiveHint: false`, `openWorldHint: true`). Every tool runs the Actor through the Apify synchronous dataset endpoint and returns clean JSON rows.

| Tool | Purpose | Key arguments |
|---|---|---|
| `transcribe_instagram_reels` | Transcribe 1-20 public reel links, `/p/` or `/tv/` links, or bare shortcodes into text with timed segments, language, and reel metadata | `reelUrls`, `language`, `maxTotalChargeUsd` |
| `transcribe_creator_reels` | Transcribe the newest reels from 1-20 public Instagram usernames or profile links | `usernames`, `maxReelsPerUsername`, `language`, `maxTotalChargeUsd` |
| `export_transcript_subtitles` | Transcribe reels and format each transcribed reel's timed segments as an SRT or WebVTT subtitle file (derived locally from `segments`) | `reelUrls` or `usernames`, `format` (`srt` / `vtt`), `maxReelsPerUsername`, `language`, `maxTotalChargeUsd` |
| `summarize_instagram_transcripts` | Run a batch and aggregate status counts, transcribed count, language mix, total duration, billed minutes, word counts, creators, and first-line hooks | `reelUrls`, `usernames`, `maxReelsPerUsername`, `language`, `maxTotalChargeUsd` |

The Actor also accepts one or two-letter language codes such as `en`, `es`, `pt`, `de`, `fr`, `it`, `hi` and `ar`. The wrapper lowercases the code and rejects values that are not two letters. It forwards `maxTotalChargeUsd` as the Apify query parameter so one MCP call cannot exceed the cap you set.

## Quick start (2 minutes)

1. Get your Apify API token from [Apify Console Integrations](https://console.apify.com/settings/integrations) and review the Actor on [Apify Store](https://apify.com/benthepythondev/instagram-reel-transcript-scraper).
2. Clone this repository (no `npm install` or `pip install` needed):

```bash
git clone https://github.com/benthepythondev00/apify-instagram-reel-transcript-scraper-mcp.git
cd apify-instagram-reel-transcript-scraper-mcp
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
    "apify-instagram-reel-transcript-scraper": {
      "url": "https://mcp.apify.com/?actors=benthepythondev/instagram-reel-transcript-scraper",
      "headers": {
        "Authorization": "Bearer YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

The hosted server exposes the Actor as `benthepythondev--instagram-reel-transcript-scraper` and returns a run record with a dataset id, so call `get-dataset-items` to read the rows.

### Claude Desktop (`configs/claude-desktop.json`)

```json
{
  "mcpServers": {
    "apify-instagram-reel-transcript-scraper": {
      "command": "node",
      "args": ["/ABSOLUTE/PATH/TO/apify-instagram-reel-transcript-scraper-mcp/src/server.mjs"],
      "env": {
        "APIFY_TOKEN": "YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

### Claude Code (`configs/claude-code.md`)

```bash
claude mcp add apify-instagram-reel-transcript-scraper \
  -e APIFY_TOKEN=YOUR_APIFY_TOKEN \
  -- node "/ABSOLUTE/PATH/TO/apify-instagram-reel-transcript-scraper-mcp/src/server.mjs"
```

### Cursor (`configs/cursor.mcp.json`) and Windsurf (`configs/windsurf.mcp.json`)

```json
{
  "mcpServers": {
    "apify-instagram-reel-transcript-scraper": {
      "command": "node",
      "args": ["/ABSOLUTE/PATH/TO/apify-instagram-reel-transcript-scraper-mcp/src/server.mjs"],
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
[mcp_servers.apify-instagram-reel-transcript-scraper]
command = "node"
args = ["/ABSOLUTE/PATH/TO/apify-instagram-reel-transcript-scraper-mcp/src/server.mjs"]

[mcp_servers.apify-instagram-reel-transcript-scraper.env]
APIFY_TOKEN = "YOUR_APIFY_TOKEN"
```

### Python runtime alternative

Replace `"command": "node"` and `"src/server.mjs"` with `"command": "python3"` and `"python/instagram_reel_transcript_scraper_apify_mcp.py"` in any config above. Both runtimes expose the exact same four MCP tools and JSON-RPC 2.0 interface.

### OpenAI Responses API and Agents SDK

- Remote MCP config: `configs/chatgpt-responses-api.json`
- Python Agents SDK stdio script: `configs/openai-agents-sdk.py`
- Ready-to-run prompts: `prompts.md`

## Live sample output (verified 2026-12-25)

The full live JSON dataset from Apify run `LuF3hLnNCQ7EjOqkD` (build `1.0.22`, dataset `MopDJW0euJOlp6Jvw`, key-value store `JTlvX47sfhZ6sM7ej`, run time 12.0 seconds, HTTP 201 in 12.7 seconds) is committed in `examples/live-sample-transcripts.json`. Request payload:

```json
{
  "reelUrls": ["https://www.instagram.com/reel/DeCPVhERA8e/"]
}
```

Excerpt from reel `DeCPVhERA8e`:

```json
{
  "status": "transcribed",
  "statusReason": null,
  "shortCode": "DeCPVhERA8e",
  "postUrl": "https://www.instagram.com/reel/DeCPVhERA8e/",
  "handle": null,
  "ownerUsername": "astro_jessica",
  "ownerFullName": "Jessica Meir",
  "language": "en",
  "languageProbability": 1,
  "durationSeconds": 27.56,
  "takenAt": "2026-10-03T14:10:18+00:00",
  "likes": 263950,
  "comments": 2852,
  "transcript": "Good morning from my dragon layer. Now that Koo 13 has arrived, I've given up my crew quarters, and I'm camping out in my dragon vehicle. Here's my view right next to my sleeping bag outside my window here, the earth, and the Koo 13 dragon. A gorgeous view. Reminds me of my best piece of advice to them. Remember to look out the window and realize where you are. And I think that kind of advice goes for everybody down on Earth as well. Have a good day.",
  "segments": [
    {"start": 0, "end": 2.44, "text": "Good morning from my dragon layer."},
    {"start": 2.44, "end": 5.92, "text": "Now that Koo 13 has arrived, I've given up my crew quarters,"}
  ],
  "scrapedAt": "2026-12-25T19:34:15.538435+00:00"
}
```

That run charged one `apify-actor-start` event and one `transcript-minute` event ($0.00605 at Free plan list prices for the 27.56-second reel). The full row in `examples/live-sample-transcripts.json` carries all 11 timed segments and the media links the Actor returns (`thumbnailUrl`, `videoUrl`, `audioUrl`).

## Apify pay-per-event pricing

Verified from [Instagram Reel Transcript Scraper on Apify](https://apify.com/benthepythondev/instagram-reel-transcript-scraper) on 2026-12-25 (live `pricingInfos`, four tiers listed):

| Apify Plan | Run Start (`apify-actor-start`, per GB, min 1) | Per Started Minute (`transcript-minute`) | Per 1,000 Transcript Minutes | One 1-minute reel total |
|---|---|---|---|---|
| Free | $0.00005 | $0.006 | $6.00 | $0.00605 |
| Bronze | $0.0000475 | $0.0057 | $5.70 | $0.0057475 |
| Silver | $0.000045 | $0.0054 | $5.40 | $0.005445 |
| Gold | $0.0000425 | $0.0051 | $5.10 | $0.0051425 |

A reel of up to 60 seconds is one started minute; a reel up to 120 seconds is two. A reel without a transcript (music, no audio, not found, private, unclear speech, too long) returns a status row and is not charged. The Apify Free plan includes $5 of monthly usage.

## Input limits and behavior

- `reelUrls` and `usernames` each accept up to 20 entries per run. `maxReelsPerUsername` is 1 to 20 (default 3).
- Language detection listens to the first 30 seconds of speech. On a reel that opens with music, noise, or a second language it can pick the wrong one; set `language` when all reels share one language.
- Only spoken audio is read. Text shown on screen is not transcribed.
- A reel named twice, or by link and under its account, is read once. Pinned reels are placed by their real date so old pinned reels do not push out new ones.
- `status` is `transcribed`, or a reason such as `no_speech`, `no_audio`, `unclear_speech`, `not_video`, `not_found`, `too_long`, `failed`, `private` or `no_reels`. `statusReason` gives one sentence of detail, including how many seconds a transcript leaves out when speech was partly unclear.
- `plays` can be `null`; `likes` and `comments` are returned when Instagram exposes them.
- The Actor runs at 1,024 MB in the current build (`1.0.22`). Three reels took about 47 to 89 seconds in builds `1.0.20` to `1.0.22`; a single reel took about 12 seconds.

## Frequently asked questions

### Does this MCP server require an Instagram login or cookies?
No. Authentication uses only your Apify API token (`APIFY_TOKEN`). The Actor reads public Instagram reels and video posts without an Instagram login or cookies. Stories and private accounts are not supported.

### Which reels cost nothing?
Only rows with `status: "transcribed"` charge `transcript-minute` events. Reels without speech, without audio, deleted or private, not video, too long, or unclear return a status row with the reason and no transcript-minute charge. Every run has the one `apify-actor-start` event.

### How do I get accurate language detection on reels that start with music?
Pass `language` as a two-letter code such as `"de"` or `"en"` on the tool call. The Actor then skips per-reel detection. Without `language` it detects from the first 30 seconds and can pick the wrong language on a reel that opens with music or noise.

### Can I export SRT or WebVTT subtitles?
Yes. `export_transcript_subtitles` runs the Actor and formats the returned `segments` into SRT (`00:00:00,000 --> 00:00:02,440`) or WebVTT (`WEBVTT` header, dot milliseconds) locally. The Actor itself returns the transcript and timed segments; the subtitle formatting is done by this wrapper at no extra Actor charge.

### What is the difference between the local stdio wrapper and Hosted Apify MCP?
This repository runs offline as a local stdio process with `APIFY_TOKEN` and calls the Actor's synchronous dataset endpoint directly. Hosted Apify MCP at `https://mcp.apify.com/?actors=benthepythondev/instagram-reel-transcript-scraper` is Apify's own remote server; it returns a run record and dataset id, so an agent calls `get-dataset-items` to read rows. Both bill the same Actor events on your Apify account.

### How do I cap Apify spend per MCP tool call?
Pass `maxTotalChargeUsd` (for example `0.10`) on any tool call. The wrapper forwards it as the `maxTotalChargeUsd` query parameter on the Apify synchronous run endpoint.

### How do I avoid paying twice for the same reels on a schedule?
The Actor does not keep a cross-run seen list in build `1.0.22`, so dedupe by `shortCode` in your workflow or caller before starting runs. The companion n8n workflow deduplicates by `shortCode`, and the MCP summary returns each row's `shortCode` so an agent can skip known reels.

### Is there an n8n or Make.com template for this Actor?
Yes. See the companion MIT-licensed repository: [benthepythondev00/apify-instagram-reel-transcript-scraper-n8n-make-templates](https://github.com/benthepythondev00/apify-instagram-reel-transcript-scraper-n8n-make-templates).

### Data use and independence
The Actor can return personal data such as public usernames, display names, captions and spoken words. You are the controller of the data you collect; make sure you have a lawful basis under the GDPR and similar laws, collect only what you need, and do not use it for unsolicited marketing. This project is independent and not affiliated with Instagram or Meta Platforms, Inc. It links only to Apify, the Actor, and its companion open-source templates.

## Run offline validation tests

```bash
node --test tests/test_wrapper.mjs
python3 -m unittest discover -s tests -p "test_*.py" -v
```

The tests cover JSON-RPC initialization, tool listing, payload and language validation, spend cap forwarding, SRT/WebVTT formatting, summary aggregation against the committed live sample row, and manifest hygiene.
