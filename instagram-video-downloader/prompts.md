# Ready-to-Use Prompts for Instagram Video Downloader MCP

Copy any prompt below into Claude Desktop, Claude Code, Cursor, VS Code, Windsurf, or Codex CLI once the MCP server is connected.

## 1. Download a public reel with a permanent non-expiring MP4 link

> Use `download_instagram_videos` for `["https://www.instagram.com/reel/DeC12b5uha9/"]` with `storeFiles: true` and `maxTotalChargeUsd: 0.10`. Return `shortCode`, `ownerUsername`, `durationSeconds`, `savedUrl`, `savedThumbnailUrl`, `expiresAt`, and the top quality label from `videos[0].qualities`.

## 2. Pull the newest public reels from a creator profile

> Call `download_creator_reels` for `["ted"]` with `maxPostsPerProfile: 5`, `postedWithinDays: 30`, and `storeFiles: true`. Output a Markdown table with `shortCode`, `postType`, `takenAt`, `durationSeconds`, `likes`, `comments`, and `savedUrl`.

## 3. Extract MP3 audio for transcription

> Use `extract_instagram_audio` for `["https://www.instagram.com/reel/DeC12b5uha9/"]` with `audioFormat: "mp3"`. Return `shortCode`, `ownerUsername`, `durationSeconds`, `savedAudioUrl`, `audioUrl`, and `caption`.

## 4. Audit a batch of URLs and summarize status and storage cost

> Run `summarize_instagram_videos` for `["https://www.instagram.com/reel/DeC12b5uha9/", "DeCPVhERA8e"]` with `storeFiles: false`. Compare total `ok` vs non-video/not-found rows, total duration, likes, highest available resolution per reel, and direct MP4 URLs.
