# Shopping Prices & Listings MCP: Amazon, Walmart, TikTok Shop, Vinted & More

[![Shopping Prices & Listings MCP connector](https://glama.ai/mcp/connectors/io.github.benthepythondev00/shopping-prices-listings/badges/score.svg)](https://glama.ai/mcp/connectors/io.github.benthepythondev00/shopping-prices-listings)

Shopping Prices & Listings MCP is a hosted Streamable HTTP server with 12 read-only tools for live shopping, marketplace and catalog data. It reads Amazon products across 10 marketplaces, Walmart US products, TikTok Shop US products, Vinted second-hand listings on 8 country sites, Marktplaats.nl classifieds, TrustMate company reviews, Adobe Stock assets, Wix App Market apps, Webflow templates, Pokemon stats and Yu-Gi-Oh card data with Cardmarket, TCGPlayer and eBay prices. No Amazon, Walmart, TikTok Shop, Vinted, Marktplaats or other site account or API key is needed. Use an MCPize subscription key: Free 50 calls/month, Pro $9 for 1,111 calls, Business $29 for 3,580 calls. Row caps are 10 to 30 rows per call.

## Remote endpoint & authentication

- **Endpoint:** `https://shopping-prices-listings.mcpize.run/mcp` (Streamable HTTP)
- **Subscription key:** Get a key at [mcpize.com/mcp/shopping-prices-listings](https://mcpize.com/mcp/shopping-prices-listings) and send `Authorization: Bearer <key>`.
- **No key:** A call without a key answers HTTP 401 `{"error": "Bearer token required"}`. Discovery methods (`initialize`, `tools/list`) are open for inspection.

```json
{
  "mcpServers": {
    "shopping-prices-listings": {
      "url": "https://shopping-prices-listings.mcpize.run/mcp",
      "headers": {
        "Authorization": "Bearer YOUR_MCPIZE_KEY"
      }
    }
  }
}
```

## Runnable Streamable HTTP client

Call `get_pokemon` directly with an MCPize Bearer key (Free 50 calls/month, Pro $9/1,111 calls, Business $29/3,580 calls):

```ts
const res = await fetch("https://shopping-prices-listings.mcpize.run/mcp", {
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
    params: { name: "get_pokemon", arguments: { pokemon: "pikachu", limit: 1 } },
  }),
});
console.log(await res.text());
```

Real call through the gateway on 2026-12-20 returned one Pokemon record: `pokemon_id` 25, `name` "pikachu", `types` "electric", `abilities` "static, lightning-rod", `height` 4, `weight` 60, `base_experience` 112 and `sprite_url` `https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/25.png`.

## Inspect on Glama

Browse the server's tools and quality score on [Glama (`benthepythondev00/apify-web-data-mcp`)](https://glama.ai/mcp/servers/benthepythondev00/apify-web-data-mcp) or the [Shopping Prices & Listings connector](https://glama.ai/mcp/connectors/io.github.benthepythondev00/shopping-prices-listings), and test calls online with [MCP Inspector](https://glama.ai/mcp/inspector).

## Tools & pricing

Every tool costs 1 MCPize call (Free 50/mo, Pro $9/1,111, Business $29/3,580).

| Tool | What it returns | Hard cap |
|---|---|---|
| `search_tiktok_shop_products` | TikTok Shop US products from links, categories or stores: price, discount, units sold, rating, brand, seller; optional variants, stock, shipping and reviews | 20 products (10 with full details), 5 links |
| `search_amazon_products` | Amazon products on 10 marketplaces: title, ASIN, price, list price, rating, review count, image, URL | 20 products, 5 pages |
| `search_walmart_products` | Walmart US products by keyword, category or link: price, was price, rating, stock, seller, position; optional details, specs and reviews | 20 products (10 full), 10 links |
| `search_vinted_listings` | Vinted second-hand listings on 8 country sites: brand, condition, size, price, currency, URL | 30 listings, 5 pages |
| `search_marktplaats_listings` | Marktplaats.nl classifieds: price in EUR, city, coordinates, seller, attributes, URL | 30 listings |
| `get_trustmate_reviews` | TrustMate company reviews: grade, text, verified status, replies, reply time and company contact, category and response metrics | 25 reviews per company, 5 companies |
| `search_adobe_stock_assets` | Adobe Stock assets and portfolios: downloads, keywords, size, orientation, AI flags, previews | 20 assets per query, 5 queries |
| `search_wix_apps` | Wix App Market apps from directory, search or category links: title, URL, description, company | 25 rows per URL, 5 URLs |
| `search_webflow_templates` | Webflow templates: title, URL, description, categories, price metadata | 25 rows per URL, 5 URLs |
| `get_pokemon` | Pokemon stats, types, abilities, height, weight and sprite by name or Pokedex ID | 1 Pokemon per lookup |
| `search_yugioh_cards` | Yu-Gi-Oh cards with Cardmarket, TCGPlayer and eBay prices, stats, sets and text | 25 cards |
| `search_ygoprodeck_cards` | YGOPRODeck card catalog: type, attribute, level, ATK/DEF, race, archetype, text, image | 25 cards |

## Plans

| Plan | Monthly price | Calls per month |
|---|---|---|
| Free | $0 | 50 |
| Pro | $9 | 1,111 |
| Business | $29 | 3,580 |

## Limits, sources and terms

- Public pages and public first-party endpoints only. Sites can change markup or block requests; the tool returns the upstream HTTP error as `ToolError`.
- No state is stored between calls. Incremental monitoring and webhook or Slack/Discord/Telegram alerts stay on the Apify Actor pages; MCPize calls are stateless because subscribers share one upstream token.
- Amazon and Walmart prices are online US prices (Amazon is available in 10 markets). Local store stock and ZIP availability are not included.
- Independent product. Not affiliated with or endorsed by Amazon, Walmart, TikTok Shop, Vinted, Marktplaats, TrustMate, Adobe Stock, Wix, Webflow, Pokemon or Yu-Gi-Oh. Use the data lawfully and follow the sources' terms.
