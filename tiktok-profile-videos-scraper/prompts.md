# Ready-to-Use AI Prompts for TikTok Profile & User Videos Scraper MCP

Copy and paste any prompt below into Claude Desktop, Claude Code, Cursor, Windsurf, VS Code, or ChatGPT after connecting the MCP server.

## 1. Export recent videos with engagement metrics
```text
Use get_tiktok_profile_videos to fetch the 20 newest posts for @nasa. Return a markdown table with date, type, plays, likes, comments, shares, saves, engagement_rate, and URL.
```

## 2. Find breakout high-engagement posts
```text
Use find_top_profile_videos for profiles ["nasa"] with maxResults 50, minPlays 250000, minEngagementRate 0.10, and excludeAds true. Rank the matches by engagement_rate and summarize why the top 3 performed well.
```

## 3. Incremental daily monitoring with postedAfter
```text
Use get_tiktok_profile_videos for profiles ["nasa", "redbull"] with postedAfter "2026-12-20" and maxResults 30. Highlight any new photo posts or videos with transcripts available.
```

## 4. Audit recurring sounds and hashtags
```text
Use analyze_profile_sounds_and_hashtags for profiles ["nasa"] with maxResults 50 and topN 10. Show the video vs photo format mix, transcript coverage, and top sounds and hashtags by combined plays.
```

## 5. Benchmark competitor TikTok profiles side-by-side
```text
Use compare_tiktok_profiles for profiles ["nasa", "spacex"] with maxResults 30. Compare median plays, max plays, median engagement rate, average saves, and any overlapping hashtags or sounds.
```
