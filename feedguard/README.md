# Feedguard — Shopify Supplier File Checker MCP Server

[![Feedguard MCP connector](https://glama.ai/mcp/connectors/io.github.benthepythondev00/feedguard/badges/score.svg)](https://glama.ai/mcp/connectors/io.github.benthepythondev00/feedguard)

Free remote MCP server that checks a supplier CSV or TSV file before it syncs to Shopify: proposed column mapping, blank and duplicate SKUs with row numbers, decimal commas, zero-stock share, negative stock, and price outliers. No account, no API key, and nothing is written to any store.

## Remote endpoint

`https://feedguard.listingrail.com/mcp` (Streamable HTTP, keyless)

### Claude Code

```bash
claude mcp add --transport http feedguard https://feedguard.listingrail.com/mcp
```

### Cursor, Windsurf, VS Code and other JSON clients

```json
{
  "mcpServers": {
    "feedguard": {
      "url": "https://feedguard.listingrail.com/mcp"
    }
  }
}
```

## Tools

- `check_supplier_csv`: Full check on pasted CSV/TSV text (`csv_text`, up to 512,000 characters; 40 calls/hour per IP).
- `get_sample_report`: Computed report for the bundled 12-row sample supplier file.
- `propose_mapping`: Supplier headers mapped to Shopify fields, with weak guesses marked.
- `get_pricing_and_limits`: Formats, size limits, privacy handling, and planned sync app pricing.

## Links

- Setup guide & docs: [feedguard.listingrail.com/mcp/](https://feedguard.listingrail.com/mcp/)
- Upload checker (.xlsx and files up to 8 MB): [feedguard.listingrail.com/](https://feedguard.listingrail.com/)
- Official MCP Registry: [registry.modelcontextprotocol.io/?q=feedguard](https://registry.modelcontextprotocol.io/?q=feedguard)
- Glama MCP Connector: [glama.ai/mcp/connectors/io.github.benthepythondev00/feedguard](https://glama.ai/mcp/connectors/io.github.benthepythondev00/feedguard)
- Privacy: [feedguard.listingrail.com/privacy](https://feedguard.listingrail.com/privacy)
