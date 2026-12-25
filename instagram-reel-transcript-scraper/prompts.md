# Ready-to-Use Prompts for Instagram Reel Transcript Scraper MCP

Copy any prompt below into Claude Desktop, Claude Code, Cursor, VS Code, Windsurf, or Codex CLI once the MCP server is connected.

## 1. Transcribe specific public reels with timestamps

> Use `transcribe_instagram_reels` for `["https://www.instagram.com/reel/DeCPVhERA8e/"]` with `language: "en"` and `maxTotalChargeUsd: 0.10`. Return `shortCode`, `ownerUsername`, `language`, `durationSeconds`, `status`, and every item in `segments` with `start`, `end`, and `text`.

## 2. Transcribe the newest reels of a creator watchlist

> Call `transcribe_creator_reels` for `["ted", "natgeo"]` with `maxReelsPerUsername: 3` and `maxTotalChargeUsd: 0.25`. Output a Markdown table with `shortCode`, `postUrl`, `ownerUsername`, `language`, `durationSeconds`, `status`, and the first 20 words of `transcript`.

## 3. Export SRT or WebVTT subtitles

> Use `export_transcript_subtitles` for `["https://www.instagram.com/reel/DeCPVhERA8e/"]` with `format: "srt"` and `maxTotalChargeUsd: 0.10`. Return `shortCode`, `cueCount`, and the full subtitle `content` block.

## 4. Summarize a batch and find spoken hooks

> Run `summarize_instagram_transcripts` for `["https://www.instagram.com/reel/DeCPVhERA8e/", "DeJ6wzUsvau"]` with `maxTotalChargeUsd: 0.15`. Report `transcribedCount`, `withoutTranscriptCount`, `statusCounts`, `languageCounts`, `billedMinutes`, `totalWords`, and each row's `hook` and `statusReason`.

## 5. Handle reels without speech

> Transcribe `["DeCPVhERA8e", "https://www.instagram.com/reel/DeJ6wzUsvau/"]` with `maxTotalChargeUsd: 0.10`. For every row with a `status` other than `transcribed`, list `shortCode`, `status`, and `statusReason`, and state that those rows are not charged.
