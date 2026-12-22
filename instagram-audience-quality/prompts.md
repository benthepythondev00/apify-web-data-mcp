# Prompt examples for the Instagram Audience Quality MCP server

These prompts work in Claude, ChatGPT, Cursor and any MCP client connected to `https://mcp.apify.com/?tools=benthepythondev/instagram-audience-quality-score`. Each example shows the natural-language prompt and the tool call a well-behaved agent should make.

The hosted server returns 5 tools. The Actor tool is `benthepythondev--instagram-audience-quality-score`; it returns the run record and the default dataset id. Read the rows with `get-dataset-items`.

## 1. Check one account

Prompt:

> Audit @humansofny's Instagram audience with 100 sampled accounts and include the scored sample. Report the grade, audience quality score, suspicious share and top three reasons.

Tool call:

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

Expected answer shape: one `audit` row for humansofny. A real run on 2026-12-21 returned score 74, grade B, 26 of 100 sampled commenters suspicious.

## 2. Audit one account cheaply

Prompt:

> Audit @natgeo without the full per-account sample, and report the score, grade and suspicious share.

Tool call:

```json
{
  "name": "benthepythondev--instagram-audience-quality-score",
  "arguments": {
    "usernames": ["natgeo"],
    "sampleSize": 100,
    "includeSample": false,
    "waitSecs": 45
  }
}
```

Expected answer shape: one `audit` row. `includeSample: false` keeps the response smaller; the price is the same per audited account. The 2026-12-21 run returned natgeo 96 (A, 4% suspicious) and nasa 91 (A, 9%). The live schema caps `usernames` at one item, so a shortlist needs one call per handle.

## 3. Vetting rule before a sponsorship

Prompt:

> Before I pay this creator for a Reel, audit their Instagram audience with 100 sampled commenters. If the grade is C or lower, show me the flagged usernames and the reasons, and say plainly that the score is a heuristic, not proof.

Suggested tool call:

```json
{
  "name": "benthepythondev--instagram-audience-quality-score",
  "arguments": {
    "usernames": ["https://www.instagram.com/natgeo/"],
    "sampleSize": 100,
    "includeSample": true
  }
}
```

The tool accepts bare handles, `@handles` and profile links. Follow-up answers should cite `top_reasons`, `signal_breakdown` and `flagged_usernames` from the row instead of inventing reasons.

## 4. Compare two engaged audiences

Prompt:

> Compare the engaged audiences of @natgeo and @nasa by running one audience quality audit with 100 commenters for each account. Explain which account has the higher suspicious share and name the signal that drives the difference.

Tool calls (one per account):

```json
{
  "name": "benthepythondev--instagram-audience-quality-score",
  "arguments": {
    "usernames": ["natgeo"],
    "sampleSize": 100,
    "includeSample": false
  }
}
```

```json
{
  "name": "benthepythondev--instagram-audience-quality-score",
  "arguments": {
    "usernames": ["nasa"],
    "sampleSize": 100,
    "includeSample": false
  }
}
```

Both accounts are sampled from recent commenters without a login. A sample below 50 read accounts returns grade `not enough sample` with no score, so ask the agent to report the sample size before comparing.

## 5. Follower sample with your own session cookie

Prompt:

> Use my own Instagram session cookie to sample the newest followers of @example and report the estimated real follower count. Do not repeat or log the cookie.

Tool call:

```json
{
  "name": "benthepythondev--instagram-audience-quality-score",
  "arguments": {
    "usernames": ["example"],
    "sampleSize": 100,
    "includeSample": false,
    "sessionCookie": "<sessionid value>"
  }
}
```

Guardrails for agents:

- Show the expected cost before the first paid run: $0.30 per audited account on Free, $0.255 on Gold and above.
- Send one username per call: the live schema caps `usernames` at one item. For a shortlist, call the tool once per handle; each audited account is one audit charge.
- Use `sampleSize: 100` for screening. The price is the same from 10 to 200.
- Treat the score as a screening heuristic, not proof that an account is fake.
- Read the `SUMMARY` key-value record or the `record_type: "error"` rows for accounts that were missing, private or unreadable; those are not charged.
- Never repeat a real `sessionCookie` in the transcript, logs or a public answer.
- Never automate actions against audited accounts.
