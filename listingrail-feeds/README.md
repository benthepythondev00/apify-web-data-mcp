# Listingrail Managed Data Feeds MCP Server

Remote Streamable HTTP MCP server at `https://listingrail.com/mcp/feeds` for B2B real estate data feeds across 22 portals (24 sources) in 13 countries.

## Quick start (keyless sample & diff inspection)

Connect Claude Desktop, ChatGPT, Cursor, Windsurf, or Claude Code directly to `https://listingrail.com/mcp/feeds`:

```json
{
  "mcpServers": {
    "listingrail-feeds": {
      "url": "https://listingrail.com/mcp/feeds"
    }
  }
}
```

Or via Claude Code CLI (add `Authorization: Bearer re_YOUR_KEY` to create and inspect daily monitors):

```bash
claude mcp add --transport http listingrail-feeds https://listingrail.com/mcp/feeds \
  --header "Authorization: Bearer re_YOUR_KEY"
```

Full 11-client setup guides and market playbooks: [listingrail.com/mcp/feeds/](https://listingrail.com/mcp/feeds/).

## Tools (7)

### Free, keyless tools (no API key needed)
- `list_feed_samples` — lists 12 live 25-row CSV/JSON feed samples, 23 normalized schema columns, delivery targets, and verified plans.
- `get_feed_sample` — reads real normalized rows from any of the 12 live samples (`rightmove`, `zoopla`, `zillow-rentals`, `realtor`, `redfin`, `zumper`, `apartments-com`, `craigslist`, `idealista`, `funda`, `leboncoin`, `immobiliare`).
- `get_change_feed_sample` — reads live 06:20 UTC daily diff rows (`new`, `price_changed` with `old_price`/`new_price`, `removed`).
- `list_feed_sources` — lists all 24 portal sources across 13 countries with location format and filter keys.

### Authenticated daily monitor tools (free key at [listingrail.com/mcp/feeds/#key](https://listingrail.com/mcp/feeds/#key))
- `create_daily_monitor` — creates a recurring 06:20 UTC daily monitor with optional public `webhook_url`.
- `list_monitors` — lists your active monitors, plan slot limits, and latest change counts.
- `get_monitor_changes` — returns the latest daily diff report for a monitor ID.

## Verified Pricing
- **Free:** $0 — keyless samples + 250 listings/mo + 1 daily monitor (no card)
- **Starter:** $49/mo ($470/yr, 20% off) — 25,000 listings/mo + 3 daily monitors
- **Growth:** $149/mo ($1,430/yr, 20% off) — 90,000 listings/mo + 10 daily monitors
- **Feed:** $499/mo ($4,790/yr, 20% off) — 250,000 search credits + 25 unmetered daily monitors (0 credits/check)
- **Managed Custom Feed:** from $199/mo (dedicated S3, Snowflake, BigQuery, Postgres, Sheets, or Webhook delivery)

## Links
- Hub & 8 pipeline playbooks: [listingrail.com/mcp/feeds/](https://listingrail.com/mcp/feeds/)
- Markdown reference: [listingrail.com/mcp/feeds.md](https://listingrail.com/mcp/feeds.md)
- Privacy policy: [listingrail.com/privacy/](https://listingrail.com/privacy/)
