# Prompt examples for Instagram Posts Scraper MCP

Use these prompts in Claude Desktop, Claude Code, Cursor or ChatGPT once the MCP server is connected.

## 1. Competitor content audit

> Use `benthepythondev--instagram-posts-scraper` to fetch the latest 20 posts from `natgeo` and `nasa`. Group results by `media_type` (image, video, carousel) and rank the top 5 posts by `likes + comments`.

## 2. Campaign hashtag tracking with a date window

> Run `benthepythondev--instagram-posts-scraper` for `nike` with `maxResults: 30` and `postedAfter: "2026-12-01"`. List every unique hashtag, count how often it appears, and flag any post where `is_paid_partnership` is true.

## 3. Reel vs carousel performance comparison

> Fetch the 15 newest posts from `natgeo` using `benthepythondev--instagram-posts-scraper`. Compare average likes and comments for `record_type == "reel"` against `media_type == "carousel"` and include direct post URLs.

## 4. Export a clean CSV brief for a content team

> Scrape the 10 latest posts from `humansofny` with `benthepythondev--instagram-posts-scraper` and format a Markdown table with `posted_at`, `media_type`, `likes`, `comments`, first 100 characters of `caption`, and `url`.
