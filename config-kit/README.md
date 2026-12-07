# MCP config kit

One manifest that adds five of our scraper tools to Claude Desktop, Claude Code, Grok Build (the editor formerly called Cursor), any other MCP client, and the VS Code Copilot plugin. Each tool runs on your own Apify account at the Actor's Store price, and none of them needs a login, cookie or API key for the site it reads.

## What the five tools return

| Tool | What you get back | Price on the Free plan |
|---|---|---|
| [Reddit Scraper](https://apify.com/benthepythondev/reddit-scraper) | Public posts with their full nested comment threads, or one row per comment for a spreadsheet | $0.003 per row |
| [Tech Stack Detector](https://apify.com/benthepythondev/tech-stack-detector) | A domain's email provider, DNS-verified SaaS tools, CMS, frameworks, analytics and payment stack | $0.002875 per site |
| [Best Buy Scraper](https://apify.com/benthepythondev/bestbuy-scraper) | SKUs, prices, deals and open-box offers, plus new-product and price-drop rows between runs | $0.0025 per product |
| [Craigslist Real Estate Scraper](https://apify.com/benthepythondev/craigslist-real-estate-scraper) | FSBO homes and rentals with neighborhood price versus median, scam flag, by-owner flag and a 0-100 lead score | $0.010 per listing ($7.00 per 1,000) |
| [Remote Jobs Aggregator](https://apify.com/benthepythondev/remote-jobs-aggregator) | Jobs from seven boards, each tagged worldwide or country-restricted with the employer's own sentence as proof | $0.006 per job ($6.00 per 1,000) |

## Where the manifest goes

| Client | Put `mcp.json` here |
|---|---|
| Claude Code | the project root as `.mcp.json`, or register it for every project with `claude mcp add --transport http apify-scrapers "https://mcp.apify.com/?tools=benthepythondev/reddit-scraper,benthepythondev/tech-stack-detector,benthepythondev/bestbuy-scraper,benthepythondev/craigslist-real-estate-scraper,benthepythondev/remote-jobs-aggregator"` |
| Claude Desktop | paste its `mcpServers` object into `claude_desktop_config.json`, then restart the app |
| Grok Build (formerly Cursor) | its MCP settings, as the same `mcpServers` object |
| VS Code, other Copilot clients | install the Apify plugin, then point a custom server at the same URL |

The first connection opens Apify's sign-in page and you approve access there. A client that cannot do that flow sends an Apify API token instead: add `"headers": {"Authorization": "Bearer YOUR_APIFY_TOKEN"}` next to the `url`. Either way the token stays in your client config, and runs are billed to your own Apify account.

## Run one tool instead of five

Each Actor has its own address, so paste one line instead of the whole list:

```
https://mcp.apify.com/?tools=benthepythondev/<actor-name>
```

The `tools` parameter replaces the server's default tool set, so list every Actor you want and nothing else. Point the parameter at `search-actors` if you would rather let the assistant find Actors by itself.

## What a call does

Each Actor becomes one tool named `benthepythondev--<actor-name>`. The server also adds four run helpers whether or not you ask for them: `get-actor-run`, `get-dataset-items`, `get-key-value-store-record` and `abort-actor-run`. A call returns the run and its dataset id, and `get-dataset-items` returns the rows, with limit, offset and field filtering.

`call-actor` waits up to 45 seconds for a run, so a large Best Buy category or a long job-board sweep comes back as a dataset id you read on the next call. The server answers at most 20 requests per second per account.

## Build the manifest yourself

Apify's configurator at [mcp.apify.com](https://mcp.apify.com) generates the same block for a chosen set of Actors, and `apify mcp install <client>` writes the client's file for you. Both are useful when your client has moved its config path since this kit was written.
