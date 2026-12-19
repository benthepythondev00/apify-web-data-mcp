# Business Data: Open Data, Crypto & Startups MCP

[![Business Data MCP connector](https://glama.ai/mcp/connectors/io.github.benthepythondev00/business-open-data-crypto/badges/score.svg)](https://glama.ai/mcp/connectors/io.github.benthepythondev00/business-open-data-crypto)

Business Data: Open Data, Crypto & Startups MCP is a hosted Streamable HTTP server with 19 read-only tools covering live crypto tickers, Crypto Fear & Greed Index, Bitcoin network and chain statistics, Bank of Canada FX series, government open-data portals (ArcGIS Hub, Australia, Austin, Buffalo, Berlin, Brussels), startup directories (BetaList, BetaPage) and SourceForge software directory listings. No external API keys or logins required. Pay per call without an account via x402 ($0.01 USDC on Base, HTTP 402), or use an MCPize subscription key (Free 50 calls/month, Pro $9/1,234, Business $29/3,977).

## Remote endpoint & authentication

- **Endpoint:** `https://business-open-data-crypto.mcpize.run/mcp` (Streamable HTTP)
- **Keyless x402:** Call without an `Authorization` header to receive an HTTP 402 challenge priced at **$0.01 USDC on Base** per call across all 19 tools.
- **Subscription key:** Get a key at [mcpize.com/mcp/business-open-data-crypto](https://mcpize.com/mcp/business-open-data-crypto) and send `Authorization: Bearer <key>`.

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

Call `get_crypto_fear_greed_now` directly with an MCPize Bearer key (Free 50 calls/month, Pro $9/1,234, Business $29/3,977):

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

## Runnable x402 pay-per-call client (`x402-fetch` + `viem`)

Call `get_crypto_fear_greed_now` without an API key or account. The `BigInt(10_000)` cap refuses any payment above **$0.01 USDC** (6 decimals on Base):

```ts
// npm install x402-fetch viem
import { wrapFetchWithPayment } from "x402-fetch";
import { createWalletClient, http } from "viem";
import { privateKeyToAccount } from "viem/accounts";
import { base } from "viem/chains";

const wallet = createWalletClient({
  account: privateKeyToAccount(process.env.PRIVATE_KEY as `0x${string}`),
  chain: base,
  transport: http(),
});
const fetchWithPay = wrapFetchWithPayment(fetch, wallet, BigInt(10_000)); // max $0.01 USDC
const res = await fetchWithPay("https://business-open-data-crypto.mcpize.run/mcp", {
  method: "POST",
  headers: { "Content-Type": "application/json", Accept: "application/json, text/event-stream" },
  body: JSON.stringify({ jsonrpc: "2.0", id: 1, method: "tools/call", params: { name: "get_crypto_fear_greed_now", arguments: {} } }),
});
console.log(await res.text());
```

## Inspect on Glama

Browse the server's tools and quality score on [Glama (`benthepythondev00/apify-web-data-mcp`)](https://glama.ai/mcp/servers/benthepythondev00/apify-web-data-mcp) or the [Business Data connector](https://glama.ai/mcp/connectors/io.github.benthepythondev00/business-open-data-crypto), and test calls online with [MCP Inspector](https://glama.ai/mcp/inspector).

## Tools & per-tool cost

Every tool below costs **$0.01 USDC on Base via x402** or 1 MCPize call (Free 50/mo, Pro $9/1,234, Business $29/3,977).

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
| `list_austin_datasets` | Open Data | City of Austin (Texas) open-data portal datasets |
| `list_buffalo_datasets` | Open Data | City of Buffalo (New York) open-data portal datasets |
| `list_berlin_datasets` | Open Data | Dataset packages from daten.berlin.de |
| `list_brussels_datasets` | Open Data | City of Brussels open-data portal datasets |
| `list_betalist_startups` | Startups | New startups from BetaList (up to 3 pages) |
| `list_betapage_products` | Startups | New products from BetaPage / PitchWall (up to 3 pages) |
| `search_sourceforge_software` | Software directory | SourceForge B2B software and open-source listings with vendor, category, rating, review count, product URL and description (up to 3 pages, 50 rows per call) |

## Plans

| Plan | Quota & price | Effective cost per call |
|---|---|---|
| x402 pay-per-call | No account or API key; HTTP 402 | $0.01 USDC on Base |
| Free | 50 calls / month ($0) | $0 |
| Pro | 1,234 calls / month ($9/mo) | ~$0.0073 |
| Business | 3,977 calls / month ($29/mo) | ~$0.0073 |

## FAQ

### Do I need exchange or government portal API keys?
No. All 19 tools read public APIs, open-data catalogues and SourceForge pages behind a single MCPize Bearer key or $0.01 USDC x402 payment.

### How many calls does a tool invocation use?
Every tool call counts as 1 x402 payment ($0.01 USDC on Base) or 1 MCPize subscription call regardless of how many rows or datasets are returned.

### Can an agent call Business Data without creating an account?
Yes. Calling `https://business-open-data-crypto.mcpize.run/mcp` without an `Authorization` header returns an HTTP 402 x402 payment challenge for $0.01 USDC on Base.

### Can an agent search SourceForge software listings?
Yes. `search_sourceforge_software` takes up to 3 SourceForge directory, category, search or product page URLs and returns each product's title, vendor, category, rating, review count, product URL and description from the same 1 MCPize call or $0.01 USDC x402 payment.

## Links

- MCPize listing & API keys: [mcpize.com/mcp/business-open-data-crypto](https://mcpize.com/mcp/business-open-data-crypto)
- Official MCP Registry: `io.github.benthepythondev00/business-open-data-crypto`
- Glama MCP Connector: [glama.ai/mcp/connectors/io.github.benthepythondev00/business-open-data-crypto](https://glama.ai/mcp/connectors/io.github.benthepythondev00/business-open-data-crypto)
