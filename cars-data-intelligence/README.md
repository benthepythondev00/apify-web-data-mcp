# Cars Data Intelligence MCP: Cars.com, IAAI Salvage & AutoScout24

[![Cars Data Intelligence MCP connector](https://glama.ai/mcp/connectors/io.github.benthepythondev00/cars-data-intelligence/badges/score.svg)](https://glama.ai/mcp/connectors/io.github.benthepythondev00/cars-data-intelligence)

Cars Data Intelligence MCP is a hosted Streamable HTTP server with 3 read-only tools for live vehicle listings and salvage auction data. It reads Cars.com US inventory (deal rating, price history, VIN, CARFAX flags, dealer details and a 0-100 flip score), IAAI salvage auction lots (damage, title, odometer, keys, branch, auction time, bids, ACV and images) and AutoScout24 European listings (price, mileage, fuel, transmission, seller and location). No Cars.com, IAAI or AutoScout24 account or API key is needed. Use an MCPize subscription key: Free 50 calls/month, Pro $9 for 916 calls, Business $29 for 2,954 calls. Every tool is hard capped at 20 vehicles per call.

## Remote endpoint & authentication

- **Endpoint:** `https://cars-data-intelligence.mcpize.run/mcp` (Streamable HTTP)
- **Subscription key:** Get a key at [mcpize.com/mcp/cars-data-intelligence](https://mcpize.com/mcp/cars-data-intelligence) and send `Authorization: Bearer <key>`.
- **No key:** A call without a key answers HTTP 401 `{"error": "Bearer token required"}`. Discovery methods (`initialize`, `tools/list`) are open for inspection.

```json
{
  "mcpServers": {
    "cars-data-intelligence": {
      "url": "https://cars-data-intelligence.mcpize.run/mcp",
      "headers": {
        "Authorization": "Bearer YOUR_MCPIZE_KEY"
      }
    }
  }
}
```

## Runnable Streamable HTTP client

Call `search_cars_com_listings` directly with an MCPize Bearer key (Free 50 calls/month, Pro $9/916 calls, Business $29/2,954 calls):

```ts
const res = await fetch("https://cars-data-intelligence.mcpize.run/mcp", {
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
    params: {
      name: "search_cars_com_listings",
      arguments: { zip_code: "10001", stock_type: "used", make: "toyota", max_price: 30000, limit: 1 },
    },
  }),
});
console.log(await res.text());
```

Real call through the gateway on 2026-12-19 returned one vehicle (44 fields): `title` "USED 2024 Toyota Corolla LE", `price` 18827, `mileage` 53057, `deal_rating` "great_deal", `price_vs_market` 875, `vin` "5YFB4MDE2RP159549", `days_on_market` 19, `flip_score` 72 and dealer "New Rochelle Toyota" (rating 4, 659 reviews, New Rochelle, NY 10801).

## Inspect on Glama

Browse the server's tools and quality score on [Glama (`benthepythondev00/apify-web-data-mcp`)](https://glama.ai/mcp/servers/benthepythondev00/apify-web-data-mcp) or the [Cars Data Intelligence connector](https://glama.ai/mcp/connectors/io.github.benthepythondev00/cars-data-intelligence), and test calls online with [MCP Inspector](https://glama.ai/mcp/inspector).

## Tools & pricing

Every tool costs 1 MCPize call (Free 50/mo, Pro $9/916, Business $29/2,954) and returns at most 20 vehicles.

| Tool | What it returns | Inputs | Hard cap |
|---|---|---|---|
| `search_cars_com_listings` | Cars.com US listings: title, price, mileage, deal_rating, price_vs_market, average_market_price, vin, carfax flags, price_history, original_list_price, price_drop_amount, days_on_market, dealer, photos and flip_score | `zip_code`, `radius_miles`, `stock_type`, `make`, `model`, year and price ranges, `max_mileage`, `deal_rating`, `listing_urls`, `include_dealer_info`, `include_photos`, `include_flip_score`, `limit` | 20 vehicles, 5 URLs |
| `search_iaai_vehicles` | IAAI salvage auction lots: salvage_id, stock_number, title, vin_mask, primary_damage, secondary_damage, loss_type, title_document, title_state, odometer, run_and_drive, key_available, engine, transmission, branch, auction_datetime, current_bid, buy_now_price, actual_cash_value, estimated_repair_cost, images | `keyword` or `start_urls`, `include_details`, `limit` | 20 vehicles, 5 URLs |
| `search_autoscout24_listings` | AutoScout24 European listings: title, url, brand, model, configuration, price, currency, mileage, fuel_type, transmission, condition, engine_displacement, seller_name, seller_city, seller_country, images | `search_urls` (autoscout24.com, .de, .at, .fr, .it, .es, .nl, .be, .pl), `limit` | 20 listings per link, 5 URLs |

Typical call time is 5 to 90 seconds because each call runs our production Apify Actors. Cars.com and IAAI calls cost $0.0025 to $0.003 per vehicle upstream, included in the MCPize plan price.

## Plans

| Plan | Monthly price | Calls per month |
|---|---|---|
| Free | $0 | 50 |
| Pro | $9 | 916 |
| Business | $29 | 2,954 |

## Limits, sources and terms

- Public data only. IAAI masks the last 6 VIN characters for logged-out visitors, so `vin_mask` shows them masked (for example `5TDZA3EH9CS******`). Optional fields can be null when the source omits them.
- No state is stored between calls. Cars.com incremental mode is never enabled because subscribers share one upstream token.
- `flip_score` and deal ratings are estimates from the source or computed signals. Verify with the dealer before buying.
- Independent product. Not affiliated with or endorsed by Cars.com, IAAI or AutoScout24. Use the data lawfully and follow the sources' terms.
