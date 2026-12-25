# Example Prompts for Douyin Video Scraper MCP

Copy and paste any prompt below into Claude Desktop, Claude Code, Cursor, Windsurf, VS Code, or Codex CLI after connecting `apify-douyin-video-scraper`.

## 1. Download a Douyin video without watermark
> Use `download_douyin_videos` on `https://www.douyin.com/video/7721926200691641626` with `maxTotalChargeUsd: 0.05`. Return the post ID, creator name, duration, `videoQuality`, no-watermark `videoUrl`, `audioUrl`, and engagement counts.

## 2. Extract MP3 audio and music metadata for transcription
> Use `extract_douyin_audio` on `["7721926200691641626", "7721933563012173083"]` and output a clean table of video ID, author, `musicTitle`, `isOriginalSound`, `durationSeconds`, and `audioUrl`.

## 3. Enrich Douyin posts with top comments and creator followers
> Call `fetch_douyin_comments_and_creator` on `["https://www.douyin.com/video/7721926200691641626"]` with both `includeComments` and `includeAuthorDetails` set to true. Summarize the creator's verification status, `mplatformFollowersCount`, and the top 5 comments by likes.

## 4. Summarize a batch of Douyin share links
> Call `summarize_douyin_videos` on these Douyin links and report how many succeeded (`okCount`), the `qualityCounts` breakdown, total likes and saves, top hashtags, and per-creator totals.
