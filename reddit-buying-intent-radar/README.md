# Reddit Buying-Intent & Competitor-Burn Lead Radar MCP

[![Reddit Buying-Intent & Competitor-Burn Lead Radar MCP connector](https://glama.ai/mcp/connectors/io.github.benthepythondev00/reddit-buying-intent-radar/badges/score.svg)](https://glama.ai/mcp/connectors/io.github.benthepythondev00/reddit-buying-intent-radar)

Reddit Buying-Intent & Competitor-Burn Lead Radar MCP is a hosted Streamable HTTP server with 2 read-only tools for finding fresh Reddit posts where buyers ask for a tool recommendation, compare vendors, or complain about a competitor. It returns scored, noise-filtered leads as JSON for Claude, Cursor, VS Code and any MCP client. No Reddit login or API key is needed. Use an MCPize key (Free 25 calls/month, Pro $9 for 250 calls, Business $29 for 1,000 calls) or pay per call with x402 at $0.01 USDC on Base.

## Remote endpoint & authentication

- **Endpoint:** `https://reddit-buying-intent-radar.mcpize.run/mcp` (Streamable HTTP)
- **Subscription key:** Get a key at [mcpize.com/mcp/reddit-buying-intent-radar](https://mcpize.com/mcp/reddit-buying-intent-radar) and send `Authorization: Bearer <key>`.
- **Keyless x402:** `tools/call` without a key answers HTTP 402 with an x402 payment requirement of $0.01 USDC on Base, so an x402-capable client can pay per call without an MCPize account.
- **Runs on our Apify Actor:** each call runs `benthepythondev/reddit-buying-intent-radar` on our account. No Reddit login, cookie or API key is required.

```json
{
  "mcpServers": {
    "reddit-buying-intent-radar": {
      "type": "http",
      "url": "https://reddit-buying-intent-radar.mcpize.run/mcp",
      "headers": {
        "Authorization": "Bearer YOUR_MCPIZE_KEY"
      }
    }
  }
}
```

## Connect in Claude, Cursor and VS Code

**Claude Code:**

```bash
claude mcp add --transport http reddit-buying-intent-radar https://reddit-buying-intent-radar.mcpize.run/mcp --header "Authorization: Bearer YOUR_MCPIZE_KEY"
```

**Claude Desktop:** add the `mcpServers` JSON above to `claude_desktop_config.json`.

**Cursor:** add the same `mcpServers` block to `~/.cursor/mcp.json` or `.cursor/mcp.json` in the project.

**VS Code:** use `servers` in `.vscode/mcp.json`:

```json
{
  "servers": {
    "reddit-buying-intent-radar": {
      "type": "http",
      "url": "https://reddit-buying-intent-radar.mcpize.run/mcp",
      "headers": {
        "Authorization": "Bearer ${input:mcpize-key}"
      }
    }
  }
}
```

## Tools & pricing

Every tool costs 1 MCPize call (Free 25/mo, Pro $9/250, Business $29/1,000) or $0.01 USDC via x402, and returns at most 20 leads per call.

| Tool | What it returns | Inputs | Hard cap |
|---|---|---|---|
| `find_buying_intent_leads` | Scored buying-intent leads from targeted subreddits: `intentType` (`buying_recommendation`, `competitor_burn`, `switching_vendor`, `hiring_agency`), `urgencyScore` (1-10), `mentionedCompetitors`, `painPoints`, `budgetSignals`, `buyerProfile`, `publicBusinessDomain`, the post fields and per-subreddit status rows | `subreddits` (1-10, default `SaaS`, `CRM`, `shopify`), `product_description`, `competitor_names` (up to 20), `intent_phrases` (up to 50), `max_age_hours` (1-168, default 24), `min_urgency_score` (1-10, default 6), `max_posts_per_subreddit` (1-100, default 50), `include_status` | 10 subreddits, 100 posts per subreddit, 20 returned rows |
| `find_competitor_complaints` | Posts complaining about named competitors or asking for alternatives, with the same scoring fields and per-subreddit status counts | `competitor_names` (required, 1-20), `subreddits` (1-10, default `SaaS`, `CRM`, `smallbusiness`), `product_description`, `max_age_hours` (1-168, default 72), `min_urgency_score` (1-10, default 5), `max_posts_per_subreddit` (1-100, default 50) | 20 competitors, 10 subreddits, 100 posts per subreddit, 20 returned rows |

## Plans

| Plan | Monthly price | Calls per month |
|---|---|---|
| Free | $0 | 25 |
| Pro | $9 | 250 |
| Business | $29 | 1,000 |
| x402 | $0.01 USDC per call on Base | No monthly plan |

## Sample lead

A real run on the default input (r/SaaS, 2026-11-26) returned this lead (post text shortened, handle replaced):

```json
{
  "rowType": "lead",
  "id": "1y656dn",
  "title": "Best Stripe alternatives? Cheaper payment gateway for SaaS subscriptions",
  "subreddit": "SaaS",
  "permalink": "https://www.reddit.com/r/SaaS/comments/1y656dn/best_stripe_alternatives_cheaper_payment_gateway/",
  "matchedPhrases": ["alternative", "alternatives", "cheaper"],
  "mentionedCompetitors": ["Stripe"],
  "intentType": "buying_recommendation",
  "urgencyScore": 7,
  "painPoints": ["High transaction fees once billing, tax, and international cards are added"],
  "budgetSignals": [],
  "buyerProfile": "New SaaS founder dealing with US and European subscribers for recurring and one-time payments",
  "publicBusinessDomain": null
}
```

## Limits, sources and terms

- Public Reddit posts from the subreddits you name, read only; it never posts, comments or sends direct messages and never guesses emails or personal profiles. `publicBusinessDomain` is filled only when the poster wrote a company website in the post or their public bio.
- Each call samples the newest posts in the lookback window (default 24 hours for buying intent, 72 hours for competitor complaints) and runs an LLM classifier over posts that pass a phrase pre-filter. Fresh posts can be missed, and an empty result comes with per-subreddit status counts explaining what was checked and filtered.
- Calls are stateless: monitor deduplication is disabled so subscribers never share state in our account. Results are snapshots, not a stored history.
- Typical call time is 10-60 seconds; the server caps each upstream run at 150 seconds, 256 MB and $0.15 of upstream spend.
- Independent product. Not affiliated with or endorsed by Reddit. Use the data lawfully and follow Reddit's User Agreement and community rules.
