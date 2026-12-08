# Listingrail Property Listings MCP: 24 Portals in 13 Countries

Listingrail Property Listings MCP is a hosted Streamable HTTP server with 3 tools for querying live sale and rental listings across 24 real estate portals in 13 countries including Zillow, Redfin, Realtor, Rightmove, Idealista, ImmoScout24, and Bayut. Plans start with 250 free listings/month (1 credit per returned listing, 0 credits on failed reads) with no scraping setup.

## Connect

Create a free API key at [Listingrail](https://listingrail.com/?utm_source=pulsemcp&utm_medium=directory#key) and add this server to Claude Code, Cursor, or any Streamable HTTP MCP client:

```json
{
  "mcpServers": {
    "listingrail": {
      "url": "https://listingrail.com/mcp",
      "headers": {
        "Authorization": "Bearer re_YOUR_LISTINGRAIL_KEY"
      }
    }
  }
}
```

## Tools, per-call cost & hard caps

`list_sources` is free and returns every portal key, country, and accepted filter. `search_listings` and `get_listing` charge 1 credit per returned listing (250 free listings/month, Pro $19/5,000, Scale $49/25,000) and charge 0 credits when an upstream portal read fails.

| Tool | Real Estate Data | Credit cost | Bound parameters |
|---|---|---|---|
| `list_sources` | All 24 supported portals, countries, location formats & filters | Free (0 credits) | Static catalog |
| `search_listings` | Normalized live sale & rental listings in one schema | 1 credit per listing returned | `limit`, `offset`, `filters` |
| `get_listing` | Full property record by listing URL (where `details=true`) | 1 credit per listing | Single listing URL |

## Compact JSON sample (`list_sources`)

```json
{
  "sources": [
    {
      "source": "zillow",
      "countries": ["US"],
      "kinds": ["sale"],
      "filters": ["minPrice", "maxPrice", "minBeds"],
      "location": "City and state, ZIP code or Zillow search link, e.g. 'Austin, TX'",
      "details": false,
      "credits_per_row": 1
    }
  ]
}
```

## How it compares to Firecrawl and Apify MCP

Firecrawl and Apify MCP scrape individual real estate sites into raw HTML or site-specific schemas that vary across every country and portal. Listingrail MCP normalizes 24 property portals across 13 countries into one compact JSON listing schema (price, currency, beds, baths, area, address, coordinates, photos, agent) with a free `list_sources` discovery call, `limit` caps, and zero credits charged on failed reads.

## FAQ

### How do I query live Zillow, Rightmove, and Idealista listings in Claude or Cursor?
Add `https://listingrail.com/mcp` as a Streamable HTTP server with a free key from [Listingrail](https://listingrail.com/?utm_source=pulsemcp&utm_medium=directory). Call `list_sources` first to check exact location formats and filters, then call `search_listings` with a `limit` to fetch normalized JSON rows.

### How much does a call cost?
`list_sources` is free, and `search_listings` and `get_listing` cost 1 credit per listing returned, with 250 free listings/month on the Free plan and paid tiers starting at $19/month for 5,000 listings. Failed portal reads charge 0 credits, and `limit` caps how many listings a single agent call can return.

### How is this different from Firecrawl or Apify MCP?
Firecrawl and Apify MCP require separate scrapers, proxies, and parsers for every real estate portal and can burn credits on blocked pages. Listingrail MCP serves 24 portals in one unified JSON schema with strict OpenAI/Claude/Cursor tool validation and zero charge on failed upstream reads.
