# Claude Code

Add the hosted Apify MCP server as a remote Streamable HTTP server. Run this outside a `claude` session:

```bash
claude mcp add --transport http --scope user instagram-audience-quality \
  "https://mcp.apify.com/?tools=benthepythondev/instagram-audience-quality-score" \
  --header "Authorization: Bearer $APIFY_TOKEN"
```

If you prefer interactive sign-in, omit the `--header` line and let Claude open Apify's OAuth page on first connect. Confirm the server is registered with `claude mcp list`.

The hosted server returned 5 tools on 2026-12-22: `benthepythondev--instagram-audience-quality-score`, `get-actor-run`, `get-dataset-items`, `get-key-value-store-record` and `abort-actor-run`.

Prompt examples after connecting:

- "Audit @humansofny's Instagram audience with sampleSize 100, include the scored sample, and summarize the grade, suspicious share and top three reasons."
- "Run an audience audit for @natgeo, then one for @nasa, without the per-account sample, then rank the two accounts by audience quality score."
- "Check whether @natgeo looks like a safe influencer pick: call the Instagram audience audit, read the dataset row and explain each flag signal."

The Actor tool returns the run record and the default dataset id first. Call `get-dataset-items` with that dataset id to read the audit rows. See `../prompts.md` for more examples with their tool arguments.
