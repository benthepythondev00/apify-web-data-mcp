# Business Data: Open Data, Crypto & Startups MCP

[![Business Data MCP connector](https://glama.ai/mcp/connectors/io.github.benthepythondev00/business-open-data-crypto/badges/score.svg)](https://glama.ai/mcp/connectors/io.github.benthepythondev00/business-open-data-crypto)

Business Data: Open Data, Crypto & Startups MCP is a hosted Streamable HTTP server with 19 read-only tools covering live crypto tickers, Crypto Fear & Greed Index, Bitcoin network and chain statistics, Bank of Canada FX series, government open-data portals (ArcGIS Hub, Australia, Argentina, Austin, Buffalo, Berlin, Brussels), and startup directories (BetaList, BetaPage). No external API keys or logins required.

## Remote endpoint & authentication

- **Endpoint:** `https://business-open-data-crypto.mcpize.run/mcp` (Streamable HTTP)
- **Authentication:** MCPize Bearer API key from [mcpize.com/mcp/business-open-data-crypto](https://mcpize.com/mcp/business-open-data-crypto) (`Authorization: Bearer <key>`).

```json
{
  "mcpServers": {
    "business-open-data-crypto": {
      "url": "https://business-open-data-crypto.mcpize.run/mcp",
      "headers": {
        "Authorization": "Bearer YOUR_MCPIZE_KEY"
      }
    }
  }
}
```

## Runnable Streamable HTTP client

Call `get_crypto_fear_greed_now` directly with an MCPize Bearer key (Free 100 calls/month, Pro $9/1,000, Business $29/5,000):

```ts
const res = await fetch("https://business-open-data-crypto.mcpize.run/mcp", {
  method: "POST",
  headers: {
    "Content-Type": "application/json",
    Accept: "application/json, text/event-stream",
    Authorization: `Bearer ${process.env.MCPIZE_API_KEY}`,
  },
  body: JSON.stringify({
    jsonrpc: "2.0",
    id: 1,
    method: "tools/call",
    params: { name: "get_crypto_fear_greed_now", arguments: {} },
  }),
});
console.log(await res.text());
```

## Inspect on Glama

Browse the server's tools and quality score on [Glama (`benthepythondev00/apify-web-data-mcp`)](https://glama.ai/mcp/servers/benthepythondev00/apify-web-data-mcp) or the [Business Data connector](https://glama.ai/mcp/connectors/io.github.benthepythondev00/business-open-data-crypto), and test calls online with [MCP Inspector](https://glama.ai/mcp/inspector).

## Tools & per-tool cost

Every tool below costs 1 MCPize call (Free 100/mo, Pro $9/1,000, Business $29/5,000).

| Tool | Category | What it returns |
|---|---|---|
| `get_crypto_fear_greed_now` | Crypto | Current Crypto Fear & Greed Index (0-100) and classification |
| `get_crypto_fear_greed_history` | Crypto | Daily Crypto Fear & Greed Index history (1-50 days) |
| `get_binance_ticker` | Crypto | Binance 24-hour spot ticker (last, bid, ask, OHLC, volume) |
| `get_bitstamp_ticker` | Crypto | Bitstamp market pair ticker (OHLC, volume, VWAP, bid, ask) |
| `get_bitcoin_network_stats` | Bitcoin | Blockchain.com price, hash rate, difficulty, tx count |
| `get_blockchair_bitcoin_stats` | Bitcoin | Blockchair blocks, transactions, outputs, circulation |
| `get_bitcoin_chain_tip` | Bitcoin | BlockCypher main chain height, latest hash, peer count |
| `get_latest_bitcoin_blocks` | Bitcoin | Blockstream latest Bitcoin blocks (up to 10/call) |
| `get_bank_of_canada_series` | Macro / FX | Bank of Canada Valet FX and macroeconomic series |
| `search_arcgis_hub_datasets` | Open Data | ArcGIS Hub open GIS datasets across cities and agencies |
| `search_australia_open_data` | Open Data | Keyword search on data.gov.au |
| `list_australia_data_gov_packages` | Open Data | Dataset packages and formats from data.gov.au |
| `list_argentina_datasets` | Open Data | Dataset packages from datos.gob.ar |
| `list_austin_datasets` | Open Data | City of Austin (Texas) open-data portal datasets |
| `list_buffalo_datasets` | Open Data | City of Buffalo (New York) open-data portal datasets |
| `list_berlin_datasets` | Open Data | Dataset packages from daten.berlin.de |
| `list_brussels_datasets` | Open Data | City of Brussels open-data portal datasets |
| `list_betalist_startups` | Startups | New startups from BetaList (up to 3 pages) |
| `list_betapage_products` | Startups | New products from BetaPage / PitchWall (up to 3 pages) |

## Plans

| Plan | Quota & price | Effective cost per call |
|---|---|---|
| Free | 100 calls / month ($0) | $0 |
| Pro | 1,000 calls / month ($9/mo) | $0.009 |
| Business | 5,000 calls / month ($29/mo) | ~$0.006 |

## FAQ

### Do I need exchange or government portal API keys?
No. All 19 tools read public APIs and open-data catalogues behind a single MCPize Bearer key.

### How many calls does a tool invocation use?
Every tool call counts as 1 MCPize call regardless of how many rows or datasets are returned.

## Links

- MCPize listing & API keys: [mcpize.com/mcp/business-open-data-crypto](https://mcpize.com/mcp/business-open-data-crypto)
- Official MCP Registry: `io.github.benthepythondev00/business-open-data-crypto`
- Glama MCP Connector: [glama.ai/mcp/connectors/io.github.benthepythondev00/business-open-data-crypto](https://glama.ai/mcp/connectors/io.github.benthepythondev00/business-open-data-crypto)
