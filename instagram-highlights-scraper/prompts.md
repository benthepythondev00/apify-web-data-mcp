# Example Prompts for Instagram Highlights Scraper MCP

Copy and paste these prompts into Claude Desktop, Claude Code, Cursor, VS Code, Windsurf, or Codex CLI after connecting the MCP server.

1. **Competitor campaign audit:**
   `Use scrape_instagram_highlights on ["nasa"] with maxHighlightsPerUser 3 and list each highlight's story count, video vs image split, and link sticker destinations.`

2. **Influencer brand-mention vetting:**
   `Run extract_highlight_links_and_mentions for ["glossier", "sephora"] with maxHighlightsPerUser 5. Group all external link domains and mentioned handles by account.`

3. **Archive a specific highlight beyond the first 10:**
   `Call get_instagram_highlight_by_url with ["https://www.instagram.com/stories/highlights/18418674406093901/"] and list every story's mediaType, durationSeconds, videoUrl, and mediaLinksExpireAt.`

4. **Profile highlights summary:**
   `Run summarize_profile_highlights for ["nasa"] and report total highlights, total stories, completeness (mediaCount vs reportedCount), top link domains, and the earliest mediaLinksExpireAt timestamp.`

5. **Budget-capped research run:**
   `Scrape highlights for ["nasa", "natgeo"] with maxHighlightsPerUser 2 and maxTotalChargeUsd 0.05, then summarize which stories include audio video clips.`
