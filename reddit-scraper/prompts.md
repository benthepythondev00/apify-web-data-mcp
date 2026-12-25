# Copy-Paste Prompts for Reddit Scraper MCP

Use these prompts in Claude Desktop, Claude Code, Cursor, Windsurf, VS Code, or Codex CLI after connecting `apify-reddit-scraper-mcp` or Hosted Apify MCP (`https://mcp.apify.com/?actors=benthepythondev/reddit-scraper`).

## 1. Subreddit digest with top posts
> Use `scrape_subreddit_posts` on `r/webdev` sorted by `top` (`timeFilter: "week"`, `maxPosts: 10`, `outputFormat: "markdown"`, `maxTotalChargeUsd: 0.10`). Summarize the top 5 engineering themes with post titles, scores, comment counts, and permalinks.

## 2. Full comment thread for product or customer research
> Call `get_reddit_post_thread` on `https://www.reddit.com/r/webdev/comments/1ym7ji9/whats_the_worst_uxui_youve_ever_encountered_as_a/` with `maxComments: 100`, `expandMoreComments: true`, and `commentRows: true`. Group the highest-scored developer complaints into a structured table with author, score, depth, and path.

## 3. Strict brand or keyword monitoring (no off-topic noise)
> Run `search_reddit_posts` for `searchQuery: "home assistant"` with `sort: "new"`, `strictMatch: true`, `onlyNew: true`, `watchName: "home-assistant-mentions"`, and `maxPosts: 25`. Return only matching posts with `title`, `subreddit`, `author`, `score`, `created_utc`, and `permalink`.

## 4. Discussion benchmark across a subreddit
> Call `summarize_reddit_discussion` for `subreddit: "Python"`, `sort: "top"`, `timeFilter: "month"`, `maxPosts: 25`. Report total score, average score, total comments, most common domains, and the top 5 threads.
