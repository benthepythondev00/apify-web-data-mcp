# MCP client setup

The Instagram Audience Quality MCP server is hosted by Apify at `https://mcp.apify.com/?tools=benthepythondev/instagram-audience-quality-score`. It uses Streamable HTTP, so there is nothing to install or run locally.

## Server details

- URL: `https://mcp.apify.com/?tools=benthepythondev/instagram-audience-quality-score`
- Transport: Streamable HTTP
- Auth: Apify OAuth on first connect in OAuth-capable clients, or `Authorization: Bearer <APIFY_TOKEN>` for headless clients
- Server identity on 2026-12-22: `apify-mcp-server` 0.25.2, protocol 2025-06-18
- Tools returned on 2026-12-22: 5
  - `benthepythondev--instagram-audience-quality-score`: runs the Actor with the four input fields below plus the helper `waitSecs`.
  - `get-actor-run`, `get-dataset-items`, `get-key-value-store-record`, `abort-actor-run`: Apify run helpers.

The Actor tool returns the run record and the default dataset id. Call `get-dataset-items` with that dataset id to read the audit rows.

## Client configs

| Client | File or command |
| --- | --- |
| Generic mcp.json | Copy `mcp.json` into your client and replace `YOUR_APIFY_TOKEN`. |
| Claude Desktop | Merge `claude-desktop.json` into `claude_desktop_config.json` and replace `YOUR_APIFY_TOKEN`. OAuth-capable setups can omit the header and sign in on first connect. |
| Claude Code | Follow `claude-code.md` for the exact `claude mcp add` command. |
| Cursor | Merge `cursor.mcp.json` into `~/.cursor/mcp.json` or `.cursor/mcp.json` and replace `YOUR_APIFY_TOKEN`. |
| ChatGPT app | Follow `chatgpt.md` to add the URL under Settings > Connectors. |
| ChatGPT Responses API | Add the object in `chatgpt-responses-api.json` to the request `tools` array and replace `YOUR_APIFY_API_TOKEN`. |

## Example tool call

```json
{
  "name": "benthepythondev--instagram-audience-quality-score",
  "arguments": {
    "usernames": ["humansofny"],
    "sampleSize": 100,
    "includeSample": true,
    "waitSecs": 45
  }
}
```

A successful run writes one `audit` row for the single account in the call. Missing, private or unreadable accounts are listed in the run `SUMMARY` record and are not charged. A run needs no Instagram login; the optional `sessionCookie` switches the sample from recent commenters to the account's newest followers.

## Input fields

| Field | Type | Default | Range or notes |
| --- | --- | --- | --- |
| `usernames` | array of strings, max 1 item | `["humansofny"]` | Bare handles, `@handles` or profile links. One account per call, one audit charge per audited account. |
| `sampleSize` | integer | `100` | 10 to 200 accounts looked up per audit. Price is the same across the range. |
| `includeSample` | boolean | `true` | Adds every sampled account with signals and suspicion points to the row. |
| `sessionCookie` | string | none | Optional secret `sessionid` cookie. With it, the sample is the newest followers and the row adds `estimated_real_followers`. |
| `waitSecs` | integer | `30` | 0 to 45. Maximum seconds the hosted MCP server waits for the run before returning its current status. |

## Costs

One audit costs $0.30 per audited account on the Free plan, $0.285 on Bronze, $0.27 on Silver and $0.255 on Gold and above. The Actor start event costs $0.00005 on Free and $0.000043 on Gold and above. The Store line is from $255.00 per 1,000 audience audits. Instagram accounts that are missing, private or unreadable get a free error row.

Direct Actor page: https://apify.com/benthepythondev/instagram-audience-quality-score
