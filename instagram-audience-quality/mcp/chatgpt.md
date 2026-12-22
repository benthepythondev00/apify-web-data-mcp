# ChatGPT

ChatGPT connects to remote MCP servers in two ways: through a custom connector in the ChatGPT app, or through the Responses API MCP tool.

## ChatGPT app connector

1. Open ChatGPT settings and go to Connectors.
2. Choose Add custom connector (developer mode may be required on some plans).
3. Paste the server URL:
   `https://mcp.apify.com/?tools=benthepythondev/instagram-audience-quality-score`
4. Complete Apify's OAuth sign-in when prompted, or choose the bearer token option and paste an Apify API token from https://console.apify.com/settings/integrations.

The connector exposes the same 5 tools as the other clients: `benthepythondev--instagram-audience-quality-score` plus `get-actor-run`, `get-dataset-items`, `get-key-value-store-record` and `abort-actor-run`.

Prompt examples:

- "Use the Instagram audience quality tool to audit @humansofny with 100 sampled accounts and tell me the grade, score and top reasons."
- "Audit @natgeo and @nasa in separate calls (one account per call), skip the full sample list, and rank them by audience quality score."
- "Compare two Instagram accounts' engaged audiences using the audience quality audit and explain which one has a higher suspicious share."

## Responses API MCP tool

Add the object in `chatgpt-responses-api.json` to the `tools` array of a Responses API request. Replace `YOUR_APIFY_API_TOKEN` with an Apify API token. `require_approval` is set to `never` so the agent can call the tool without an extra confirmation prompt; switch it to `always` if you want to review each paid audit first.

```json
{
  "type": "mcp",
  "server_label": "instagram_audience_quality",
  "server_url": "https://mcp.apify.com/?tools=benthepythondev/instagram-audience-quality-score",
  "authorization": "Bearer YOUR_APIFY_API_TOKEN",
  "require_approval": "never"
}
```

Each audit runs the Apify Actor on your Apify account and costs $0.30 per audited account on the Free plan ($0.255 on Gold and above), plus the start event. State the cost before the first paid run when acting for someone else.
