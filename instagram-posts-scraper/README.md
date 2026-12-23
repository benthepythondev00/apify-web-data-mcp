# Instagram Posts Scraper: MCP Wrapper, n8n Workflow and Make Blueprint

Author: Ben Goedeke ([benthepythondev](https://apify.com/benthepythondev)) | Updated: 2026-12-23 | License: MIT | Apify Actor: [Instagram Posts Scraper - Captions, Likes, Media, No Login](https://apify.com/benthepythondev/instagram-posts-scraper)

## What is this kit?

This MIT-licensed repository packages ready-to-import **n8n** and **Make** workflow templates, copy-paste **MCP** client configs (Claude Desktop, Claude Code, Cursor, ChatGPT), and a zero-dependency Node.js stdio MCP wrapper for the public Apify Actor [`benthepythondev/instagram-posts-scraper`](https://apify.com/benthepythondev/instagram-posts-scraper) (id `RnjBkfhUrNrDD8Ig5`, build `1.0.21`). It extracts public Instagram posts, reels, carousels, captions, dates, likes, comments, plays, hashtags, mentions, locations and media links with no Instagram login, cookies or proxy setup.

## Live Apify pricing and verified run

Pricing is read directly from the live Apify Store Pay Per Event schedule for `benthepythondev/instagram-posts-scraper` (verified 2026-12-23):

| Apify plan | Price per post (`apify-default-dataset-item`) | Cost for 1,000 posts | Actor start (`apify-actor-start`) |
| --- | --- | --- | --- |
| Free | $0.0015 | $1.50 | $0.00005 |
| Bronze | $0.0014 | $1.40 | $0.0000475 |
| Silver | $0.0013 | $1.30 | $0.000045 |
| Gold | $0.0012 | $1.20 | $0.0000425 |

Verified live sample run: run [`FUbFaaja5i60UnRYR`](https://api.apify.com/v2/actor-runs/FUbFaaja5i60UnRYR) (build `1.0.21`, dataset `w1W7wKzOwwHeS2QjL`, input `{"usernames": ["natgeo"], "maxResults": 20}`, compute usage `$0.00069`). Three real rows from that dataset are committed verbatim in [`examples/sample-output.json`](examples/sample-output.json) and [`examples/sample-output.csv`](examples/sample-output.csv).

## How do you connect Instagram Posts Scraper to MCP clients?

You can connect either through Apify's hosted Streamable HTTP MCP endpoint or through the self-hosted MIT stdio wrapper in `mcp-wrapper/server.mjs`. Get your Apify API token from [Apify Console Integrations](https://console.apify.com/settings/integrations).

### Option 1: Hosted Apify MCP endpoint (recommended)

- **Endpoint:** `https://mcp.apify.com/?tools=benthepythondev/instagram-posts-scraper`
- **Primary tool:** `benthepythondev--instagram-posts-scraper`
- **Helper tools:** `get-actor-run`, `get-dataset-items`, `get-key-value-store-record`, `abort-actor-run`
- **Official MCP Registry name:** `io.github.benthepythondev00/instagram-posts-scraper`

**Claude Code (CLI):**

```bash
claude mcp add --transport http instagram-posts-scraper \
  "https://mcp.apify.com/?tools=benthepythondev/instagram-posts-scraper" \
  --header "Authorization: Bearer $APIFY_TOKEN"
```

**Cursor (`.cursor/mcp.json` or `mcp/cursor.mcp.json`):**

```json
{
  "mcpServers": {
    "instagram-posts-scraper": {
      "url": "https://mcp.apify.com/?tools=benthepythondev/instagram-posts-scraper",
      "headers": {
        "Authorization": "Bearer YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

**Claude Desktop (`mcp/claude-desktop.json`):**

```json
{
  "mcpServers": {
    "instagram-posts-scraper": {
      "command": "npx",
      "args": [
        "-y",
        "mcp-remote",
        "https://mcp.apify.com/?tools=benthepythondev/instagram-posts-scraper",
        "--header",
        "Authorization: Bearer ${APIFY_TOKEN}"
      ],
      "env": {
        "APIFY_TOKEN": "YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

For ChatGPT Developer Mode and the OpenAI Responses API, see [`mcp/chatgpt.md`](mcp/chatgpt.md) and [`mcp/chatgpt-responses-api.json`](mcp/chatgpt-responses-api.json). Ready-to-paste natural-language prompts are in [`prompts.md`](prompts.md).

### Option 2: Self-hosted MIT stdio MCP wrapper (`mcp-wrapper/server.mjs`)

If you prefer a local stdio MCP server with zero npm dependencies (Node.js 18+):

```bash
git clone https://github.com/benthepythondev00/instagram-posts-scraper-mcp-n8n.git
cd instagram-posts-scraper-mcp-n8n
APIFY_TOKEN="YOUR_APIFY_TOKEN" node mcp-wrapper/server.mjs
```

It implements MCP JSON-RPC 2.0 (`initialize`, `tools/list`, `tools/call`, `ping`) and exposes `scrape_instagram_posts`, which validates `usernames`, `maxResults`, `postedAfter`, `postedBefore` and optional `maxTotalChargeUsd` before calling the Apify `run-sync-get-dataset-items` API.

## How do you import the n8n workflow template?

File: [`workflows/n8n-instagram-posts-monitor.json`](workflows/n8n-instagram-posts-monitor.json)

1. Open your n8n workspace and select **Workflows**, then **Import from File**.
2. Choose `workflows/n8n-instagram-posts-monitor.json`.
3. Open **Set Accounts and Date Window** and edit `usernames` (up to 50 handles), `maxResults` and the rolling `postedAfter` window.
4. Open **Run Instagram Posts Scraper** and replace `YOUR_APIFY_TOKEN` with your Apify API token.
5. Open **Append Posts to Google Sheets** and replace `REPLACE_GOOGLE_SHEET_ID` with your spreadsheet ID, then set your Slack Incoming Webhook URL in **Send Slack Digest** (or disable the Slack branch if you only need Sheets).
6. Click **Test workflow** to run once, then activate the daily schedule.

The included **Normalize and Rank Posts** Code node calculates `engagement_total = likes + comments`, formats `hashtags_csv`, trims `caption_preview` to 180 characters and sorts rows by total engagement before writing to Sheets and Slack.

## How do you import the Make scenario blueprint?

File: [`workflows/make-instagram-posts-blueprint.json`](workflows/make-instagram-posts-blueprint.json)

1. In Make, open **Scenarios** and click **Create a new scenario**.
2. Click the three-dot menu at the bottom toolbar and choose **Import Blueprint**.
3. Upload `workflows/make-instagram-posts-blueprint.json`.
4. Open module 1 (**HTTP - Make a Request**), replace `YOUR_APIFY_TOKEN` in the `Authorization` header, and edit the JSON body (`usernames`, `maxResults`, optional `postedAfter`).
5. Connect your Google Sheets account in module 3 and set `REPLACE_GOOGLE_SHEET_ID`.
6. Click **Run once** to verify live rows, then enable your schedule.

## Input parameters (live build `1.0.21`)

Full schema: [`schema/input-schema.json`](schema/input-schema.json)

| Field | Type | Default | Description |
| --- | --- | --- | --- |
| `usernames` | `string[]` | `["natgeo"]` | Public usernames, `@handles` or profile URLs (1 to 50 items). |
| `maxResults` | `integer` | `20` | Maximum posts to save per account, newest first (1 to 100,000). |
| `postedAfter` | `string` | optional | UTC date `YYYY-MM-DD`; reading stops once older posts are reached. |
| `postedBefore` | `string` | optional | UTC date `YYYY-MM-DD`; only rows on or before this date are returned. |

## Live sample output (run `FUbFaaja5i60UnRYR`)

Three real rows returned for `{"usernames": ["natgeo"], "maxResults": 20}` on build `1.0.21` (dataset `w1W7wKzOwwHeS2QjL`):

| `record_type` | `code` | `username` | `posted_at` | `media_type` | `likes` | `comments` | `plays` |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `reel` | `Dg9JAcch-b6` | `pixar` | `2026-12-15T17:00:06+00:00` | `video` | `118902` | `471` | `3185601` |
| `post` | `Df147tCiAyB` | `natgeo` | `2026-11-17T12:05:09+00:00` | `carousel` | `28392` | `303` | `null` |
| `post` | `DeuOR-CjKE9` | `natgeo` | `2026-10-20T16:06:30+00:00` | `image` | `18499` | `344` | `null` |

See the complete 32-field JSON rows in [`examples/sample-output.json`](examples/sample-output.json), CSV export in [`examples/sample-output.csv`](examples/sample-output.csv), dataset schema in [`schema/dataset-schema.json`](schema/dataset-schema.json) and live MCP tool schema in [`schema/tool-schema.json`](schema/tool-schema.json).

## Frequently asked questions

### Does Instagram Posts Scraper require an Instagram login or cookies?
No. The Actor scrapes public Instagram profiles without login credentials, session cookies or user-supplied proxies.

### How can I cap spending on scheduled n8n or Make runs?
Pass `maxTotalChargeUsd` as a query parameter on the Apify `run-sync-get-dataset-items` URL (both templates default to `maxTotalChargeUsd=0.5`) and set `postedAfter` to a rolling date window so scheduled runs only fetch new posts.

### Are reels, carousels and collaborations supported?
Yes. As shown in run `FUbFaaja5i60UnRYR`, the dataset includes `record_type` (`post` or `reel`), `media_type` (`image`, `video` or `carousel`), `plays`, `video_url`, `slide_urls`, `coauthors`, `tagged_users`, `hashtags`, `mentions`, `location_name`, `music_title`, `is_pinned` and `is_paid_partnership`.

### Can I modify and self-host the MCP wrapper or workflows?
Yes. Everything in this repository is licensed under the MIT License (`LICENSE`).

### Is this project affiliated with Instagram or Meta?
No. This is an independent open-source integration kit for the [`benthepythondev/instagram-posts-scraper`](https://apify.com/benthepythondev/instagram-posts-scraper) Apify Actor and is not affiliated with, endorsed by or sponsored by Instagram or Meta.
