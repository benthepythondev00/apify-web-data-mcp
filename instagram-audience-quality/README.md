# Instagram Audience Quality MCP Server: Fake Follower Check for Claude, ChatGPT and Cursor

[![Instagram Audience Quality MCP connector](https://glama.ai/mcp/connectors/io.github.benthepythondev00/instagram-audience-quality/badges/score.svg)](https://glama.ai/mcp/connectors/io.github.benthepythondev00/instagram-audience-quality)

Audit a public Instagram account's audience from an AI client. This hosted MCP server exposes the Apify Actor `benthepythondev/instagram-audience-quality-score` as the tool `benthepythondev--instagram-audience-quality-score`, plus Apify's four run helpers. It samples 100 audience profiles, looks up each one and returns a 0 to 100 audience quality score, an A to F grade, the suspicious share, the top reasons and every sampled account. One audit costs $0.30 per audited account on the Free plan ($0.255 on Gold and above) and needs no Instagram login. Each call audits one account; the live input schema caps `usernames` at one item.

- **Hosted MCP endpoint:** `https://mcp.apify.com/?tools=benthepythondev/instagram-audience-quality-score`
- **Apify Actor page:** https://apify.com/benthepythondev/instagram-audience-quality-score
- **Owned setup page:** https://listingrail.com/tools/instagram-audience-quality-score/
- **Glama connector:** https://glama.ai/mcp/connectors/io.github.benthepythondev00/instagram-audience-quality
- **Official MCP Registry entry:** `io.github.benthepythondev00/instagram-audience-quality` version 1.0.0 ([version JSON](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.benthepythondev00%2Finstagram-audience-quality/versions/latest))
- **Real call evidence:** live run `uucxxm2biZHYaiyFr` on 2026-12-21, dataset `20a5zT2AfK5we3Vix`

## Connect in 60 seconds

The server is remote Streamable HTTP. Nothing to install or run locally. OAuth-capable clients open Apify's sign-in page on first connect; headless clients send an Apify API token as `Authorization: Bearer <APIFY_TOKEN>`. Create a token at https://console.apify.com/settings/integrations.

### Copy-paste mcp.json

```json
{
  "mcpServers": {
    "instagram-audience-quality": {
      "type": "http",
      "url": "https://mcp.apify.com/?tools=benthepythondev/instagram-audience-quality-score",
      "headers": {
        "Authorization": "Bearer YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

### Claude Desktop

Merge `mcp/claude-desktop.json` into `claude_desktop_config.json` and replace `YOUR_APIFY_TOKEN`. OAuth-capable setups can omit the headers block and sign in through Apify on first connect.

### Claude Code

```bash
claude mcp add --transport http --scope user instagram-audience-quality \
  "https://mcp.apify.com/?tools=benthepythondev/instagram-audience-quality-score" \
  --header "Authorization: Bearer $APIFY_TOKEN"
```

Details and prompt examples: `mcp/claude-code.md`.

### Cursor

Merge `mcp/cursor.mcp.json` into `~/.cursor/mcp.json` or `.cursor/mcp.json` and replace `YOUR_APIFY_TOKEN`.

### ChatGPT

In the ChatGPT app, open Settings, go to Connectors, choose Add custom connector and paste `https://mcp.apify.com/?tools=benthepythondev/instagram-audience-quality-score`. Complete Apify's OAuth flow when prompted.

For the Responses API, add the object in `mcp/chatgpt-responses-api.json` to the request `tools` array and replace `YOUR_APIFY_API_TOKEN`:

```json
{
  "type": "mcp",
  "server_label": "instagram_audience_quality",
  "server_url": "https://mcp.apify.com/?tools=benthepythondev/instagram-audience-quality-score",
  "authorization": "Bearer YOUR_APIFY_API_TOKEN",
  "require_approval": "never"
}
```

Details: `mcp/chatgpt.md`. Client overview: `mcp/README.md`.

## Copy-paste configs in this repo

| File | Use |
| --- | --- |
| `mcp.json` | Generic remote server block for Claude Desktop, Cursor or any client that reads `mcpServers`. |
| `mcp/claude-desktop.json` | Claude Desktop config block. |
| `mcp/claude-code.md` | Claude Code CLI command, verification and prompts. |
| `mcp/cursor.mcp.json` | Cursor config block. |
| `mcp/chatgpt.md` | ChatGPT custom connector steps and Responses API example. |
| `mcp/chatgpt-responses-api.json` | Responses API MCP tool object. |

## Prompt examples

Full prompts with expected tool calls are in `prompts.md`. Short versions:

- "Audit @humansofny's Instagram audience with 100 sampled accounts and include the scored sample. Report the grade, score, suspicious share and top three reasons."
- "Audit @natgeo, then @nasa, without the full sample, then rank them by audience quality score."
- "Before I sponsor this creator, audit their audience with 100 sampled commenters. If the grade is C or lower, show the flagged usernames and the reasons."
- "Audit @natgeo and @nasa in separate calls with 100 sampled commenters each, then explain which signal drives the difference in suspicious share."

Example tool call:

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

## Tools exposed

The hosted server returned 5 tools on 2026-12-22 (`apify-mcp-server` 0.25.2, protocol 2025-06-18):

| Tool | What it does |
| --- | --- |
| `benthepythondev--instagram-audience-quality-score` | Runs the audit for one account and returns the run record with the dataset id. Read the audit row with `get-dataset-items`. For a shortlist, call the tool once per handle. |
| `get-actor-run` | Reads the status and metadata of a run when `waitSecs` was too short. |
| `get-dataset-items` | Reads the audit rows from the run's dataset. Filter on `record_type === "audit"`. |
| `get-key-value-store-record` | Reads the run `SUMMARY` record, which lists accounts that were not found, private or unreadable. |
| `abort-actor-run` | Stops a running audit. |

## Inputs

Clean JSON Schema: [`schema/input-schema.json`](schema/input-schema.json). Live MCP tool descriptor: [`schema/tool-schema.json`](schema/tool-schema.json).

| Field | Type | Default | Notes |
| --- | --- | --- | --- |
| `usernames` | array of strings, max 1 item | `["humansofny"]` | Bare handles, `@handles` or profile links. One account per call, one audit charge per audited account. |
| `sampleSize` | integer | `100` | 10 to 200 profiles looked up per audit. 100 gives a score within about 10 points; the price is the same. |
| `includeSample` | boolean | `true` | Adds every sampled account with follower counts, signals and suspicion points to the row. |
| `sessionCookie` | string | none | Optional secret Instagram `sessionid` cookie. With it, the sample switches from recent commenters to the account's newest followers and the row adds `estimated_real_followers`. Use a spare account. |
| `waitSecs` | integer | `30` | 0 to 45 seconds the hosted MCP server waits for the run before returning the current status. |

No field is required by the schema. The default `usernames` value is `["humansofny"]`; pass one handle to audit that account with `sampleSize: 100` and `includeSample: true`.

## Output rows

Clean dataset JSON Schema: [`schema/dataset-schema.json`](schema/dataset-schema.json). Full example rows from a live run: [`examples/sample-output.json`](examples/sample-output.json). Single-account example input: [`examples/input.json`](examples/input.json).

Each audited account returns one row with `record_type: "audit"`:

| Field | Meaning |
| --- | --- |
| `username`, `url`, `followers`, `following`, `is_verified` | Account identity read from the public profile. |
| `sample_source`, `sample_size` | How the sample was drawn (`commenters` or `followers`) and how many accounts were scored. |
| `suspicious_accounts`, `suspicious_share_pct` | Accounts scoring 50 or more suspicion points, and their share of the sample. |
| `audience_quality_score`, `grade` | 100 minus the suspicious share; A from 85, B from 70, C from 55, D from 40, F below 40. Under 50 sampled accounts returns `not enough sample` with a null score. |
| `estimated_real_followers` | Followers times the real share, follower samples only. |
| `private_share_pct`, `verified_in_sample`, `generic_comment_share_pct` | Sample composition and comment quality signals. |
| `signal_counts`, `signal_breakdown`, `top_reasons` | Which signals appear, how many accounts show each and the top three in plain words. |
| `flagged_usernames` | Sampled accounts counted as suspicious so a human can inspect them. |
| `method`, `note`, `scraped_at` | Sampling method, confidence note and UTC audit time. |
| `sample` | Every sampled account with signals and suspicion points when `includeSample` is true. |

Missing, private or unreadable accounts get a `record_type: "error"` row or a `SUMMARY` entry, and are not charged.

Signals and points: `gone` 60, `no_posts` 30, `follow_farm` 30, `default_avatar` 25, `no_followers` 20, `empty_profile` 15, `digit_handle` 15. An account with 50 or more points counts as suspicious. Verified accounts are never flagged. The score is a heuristic screen, not proof that an account is fake.

## One real run

Live run `uucxxm2biZHYaiyFr` (build 0.1.4, dataset `20a5zT2AfK5we3Vix`, 25.8 seconds, 2026-12-21T08:28:49Z to 2026-12-21T08:29:15Z) used `{"usernames": ["humansofny", "natgeo", "nasa"], "sampleSize": 100, "includeSample": false}` under build 0.1.4, before build 0.1.7 capped `usernames` at one item per call, and returned three audit rows:

| Account | Score | Grade | Sampled | Suspicious | Suspicious share |
| --- | --- | --- | --- | --- | --- |
| humansofny | 74 | B | 100 | 26 | 26% |
| natgeo | 96 | A | 100 | 4 | 4% |
| nasa | 91 | A | 100 | 9 | 9% |

The full rows, including `signal_counts`, `top_reasons`, `signal_breakdown` and `flagged_usernames`, are in `examples/sample-output.json`.

## Pricing and limits

Pay-per-event on the caller's own Apify account. Prices active on 2026-12-22:

| Event | Free | Bronze | Silver | Gold and above |
| --- | --- | --- | --- | --- |
| `audit` (one audited account) | $0.30 | $0.285 | $0.27 | $0.255 |
| `apify-actor-start` (per run start event) | $0.00005 | $0.000048 | $0.000045 | $0.000043 |

The Store line is from $255.00 per 1,000 audience audits. One audit charge covers any `sampleSize` from 10 to 200, so there is no per-follower fee. Missing, private and unreadable accounts are listed in the summary and never charged. Apify's Free plan includes $5 of usage a month.

Limits to state plainly: the live `usernames` input takes one account per call (max 1 item), so a shortlist is one call per handle and one audit charge each. Without a session cookie the sample is the people who comment on the latest 12 posts, not the full follower list; a rerun can score a little differently as new comments arrive. Private accounts are not audited. The result is a screening signal, not a forensic proof of fake followers.

## Clean JSON schemas

| File | Schema |
| --- | --- |
| [`schema/input-schema.json`](schema/input-schema.json) | Clean JSON Schema (draft 2020-12) for the Actor and MCP tool inputs. |
| [`schema/dataset-schema.json`](schema/dataset-schema.json) | Clean JSON Schema for one dataset row, including audit and error fields. |
| [`schema/tool-schema.json`](schema/tool-schema.json) | Exact MCP tool descriptor captured from the hosted server's `tools/list` on 2026-12-22, including the tool input and output schemas. |

## Questions

**Is there an MCP server for Instagram audience quality?**
Yes. Apify hosts it at `https://mcp.apify.com/?tools=benthepythondev/instagram-audience-quality-score`. It exposes the Instagram Audience Quality Score Actor as one tool plus four run helpers and works in Claude, ChatGPT, Cursor and other Streamable HTTP MCP clients.

**Does the audit need an Instagram login or cookie?**
No. Without a login it samples commenters on the account's latest 12 posts. An optional `sessionCookie` input switches the sample to the account's newest followers and adds `estimated_real_followers`.

**How much does one audit cost?**
$0.30 per audited account on the Free Apify plan, $0.285 on Bronze, $0.27 on Silver and $0.255 on Gold and above, plus a $0.00005 start event on Free. The price is the same for 10 to 200 sampled accounts.

**What does a score mean?**
The score is 100 minus the share of sampled accounts with 50 or more suspicion points. Grades run A from 85, B from 70, C from 55, D from 40, F below 40. Scores under 50 sampled accounts return grade `not enough sample` with no score.

**Which accounts are free?**
Missing, private or unreadable accounts are reported in the run summary and are not charged.

**Is this affiliated with Instagram or Meta?**
No. This is an independent product. It reads public profile and comment data and is not affiliated with or endorsed by Instagram or Meta. Treat the score as a screening heuristic and do not automate actions against sampled accounts.

## License and disclosure

MIT licensed. Direct Actor links point to `https://apify.com/benthepythondev/instagram-audience-quality-score`.

New to Apify? [Create an account](https://apify.com/?fpr=qolupv) to get the $5 monthly Free plan usage. I may earn a commission at no extra cost to you.
