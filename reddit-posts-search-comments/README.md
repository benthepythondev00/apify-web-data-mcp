# Reddit Data MCP: Comment Trees & Date-Range Search

Reddit Data MCP is a hosted Streamable HTTP server with 9 tools for live Reddit posts, nested comment trees, keyword search, buying-intent scoring, domain mentions, and historical PullPush and Arctic Shift archives back to 2008. Every call costs 1 MCPize credit (Free 50 calls/month, Pro $9/2,163, Business $29/6,971) with hard item caps and no scraping setup.

## Connect

Get an API key on [MCPize](https://mcpize.com/mcp/reddit-posts-search-comments?utm_source=pulsemcp&utm_medium=directory) and add this server to Claude Code, Cursor, or any Streamable HTTP MCP client:

```json
{
  "mcpServers": {
    "reddit-posts-search-comments": {
      "url": "https://reddit-posts-search-comments.mcpize.run/mcp",
      "headers": {
        "Authorization": "Bearer YOUR_MCPIZE_KEY"
      }
    }
  }
}
```

## Tools, per-call cost & hard caps

Every tool costs 1 MCPize call (Free 50/mo, Pro $9/2,163, Business $29/6,971) and enforces hard row caps in the handler so an agent cannot burn credits or flood its context window. For Apify account users, the underlying actors are also available on [Apify Store](https://apify.com/benthepythondev/reddit-scraper?utm_source=pulsemcp&utm_medium=directory).

| Tool | Reddit Data | Hard cap per call | Bound parameters |
|---|---|---|---|
| `get_subreddit_posts` | Live posts from 1-5 subreddits (hot, new, top, rising) | Max 5 subreddits, 50 rows | `max_posts_per_subreddit` |
| `search_reddit` | Live keyword search across Reddit or 1-5 subreddits | Max 5 queries, 5 subreddits, 50 rows | Built-in row cap |
| `get_post_comments` | Full nested comment trees with `parent_id` and `depth` | Max 10 posts, 200 comments | Built-in comment cap |
| `get_user_posts` | Public post history for one Reddit user | 1 user, max 50 posts | `max_posts` |
| `get_reddit_archive` | Historical posts and comments by UTC date window | Max 5 subreddits, 100 posts | `max_posts`, date window |
| `search_archive_comments` | Full-text search across archived subreddit comments | 1 subreddit, max 100 comments | Date window & cap |
| `get_thread_archive` | One archived thread with nested comment tree | 1 thread, max 50 comments | `max_comments` |
| `score_buying_intent_posts` | Deterministic 0-100 buying-intent scored posts | Max 5 subreddits, 50 posts | `max_posts` |
| `get_domain_mentions` | Posts mentioning a domain with keyword sentiment | 1 domain, 5 subreddits, 50 posts | `max_posts` |

## Compact JSON sample (`get_subreddit_posts`)

```json
[
  {
    "id": "1yfplsv",
    "title": "NEXML Aegis: An Open-Source Python Framework for ML Failure Diagnosis",
    "url": "https://www.reddit.com/r/Python/comments/1yfplsv/nexml_aegis_an_opensource_python_framework_for_ml/",
    "author": "Unfair-Try3385",
    "subreddit": "Python",
    "score": 14,
    "num_comments": 5
  }
]
```

## How it compares to Firecrawl and Apify MCP

Firecrawl and Apify MCP scrape raw Reddit HTML pages that frequently hit rate limits, dump noisy markup into agent context windows, and lack date-range archive access. Reddit Data MCP returns normalized JSON posts, nested comment trees with `parent_id` and `depth`, deterministic buying-intent scores, and PullPush/Arctic Shift archive history at a fixed per-call price with hard row caps.

## FAQ

### How do I pull Reddit comment trees and date-range archives in Claude or Cursor?
Add `https://reddit-posts-search-comments.mcpize.run/mcp` as a Streamable HTTP server with your [MCPize key](https://mcpize.com/mcp/reddit-posts-search-comments?utm_source=pulsemcp&utm_medium=directory). Use `get_post_comments` for live nested trees with `parent_id` and `depth`, or `get_reddit_archive` for UTC date-window queries back to 2008 without Reddit OAuth.

### How much does a call cost?
Each tool call uses 1 MCPize credit, starting with 50 free calls/month, then Pro at $9/month for 2,163 calls ($0.0042/call) and Business at $29/month for 6,971 calls ($0.0042/call). Every tool enforces hard subreddit, post, and comment caps so agents cannot run unbounded queries.

### How is this different from Firecrawl or Apify MCP?
Firecrawl and Apify MCP return general-purpose scraped pages that require custom parsing and offer no historical Reddit archive or deterministic buying-intent scoring. This server delivers structured Reddit JSON with explicit per-call pricing, strict OpenAI/Claude/Cursor tool schemas, and enforced row caps.
