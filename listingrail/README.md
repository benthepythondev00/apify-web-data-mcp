# Listingrail — Real Estate & Property Listings MCP Server (22 Portals in 13 Countries)

Listingrail is a remote Streamable HTTP MCP server at `https://listingrail.com/mcp` that gives AI assistants live sale and rental property listings from 22 portals (24 sources) across 13 countries in one JSON schema. Every listing returns normalized price, currency, beds, baths, area, address, coordinates, photos, and agent details read from the portal at request time.

Authenticate with a Listingrail API key sent as `Authorization: Bearer re_...` (or `X-API-Key: re_...`). The Free tier includes 250 listings every month for an email address with no credit card; empty searches and failed portal reads cost 0 credits.

## Connect

Create a free API key at [listingrail.com/#key](https://listingrail.com/#key) and add the remote MCP server to Claude Code, Cursor, Windsurf, VS Code, or any Streamable HTTP MCP client:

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

Claude Code CLI:

```bash
claude mcp add --transport http listingrail https://listingrail.com/mcp \
  --header "Authorization: Bearer re_YOUR_LISTINGRAIL_KEY"
```

Full setup guides for 11 MCP clients: [listingrail.com/mcp/](https://listingrail.com/mcp/).

## Tools

Three read-only tools cover source discovery, filtered multi-portal search, and single-listing detail retrieval:

| Tool | What it returns | Cost |
|---|---|---|
| `list_sources` | All 24 source keys across 22 portals and 13 countries, accepted filters, location formats, and whether `get_listing` is supported | Free (0 credits; no key required) |
| `search_listings` | Normalized live sale and rental listings (`price`, `currency`, `beds`, `baths`, `area`, `address`, `lat`, `lng`, `photos`, `agent`), 1 to 50 per call with `offset` paging via `next_offset` up to 500 | 1 credit per listing returned |
| `get_listing` | Full property record from a `search_listings` URL (`realtor`, `redfin-rentals`, `craigslist`) | 1 credit per listing |

## Pricing

One credit equals one listing returned. `list_sources`, empty searches, and failed upstream portal reads cost 0 credits. Current plans on [listingrail.com/pricing/](https://listingrail.com/pricing/):

| Plan | Allowance | Price |
|---|---|---|
| Free | 250 listings/month + 1 daily monitor | $0 (no card) |
| Pack | 2,500 listings (one-time) + 1 daily monitor | $9 once ($0.0036/listing) |
| Lite | 2,500 listings/month + 1 daily monitor | $10/month ($0.0040/listing) |
| Starter | 25,000 listings/month + 3 daily monitors | $49/month ($0.0020/listing) or $470/year |
| Growth | 90,000 listings/month + 10 daily monitors | $149/month ($0.0017/listing) or $1,430/year |
| Feed | 250,000 listings/month + 25 daily monitors | $499/month or $4,790/year |

## Supported portals (22 portals, 24 sources, 13 countries)

- **United States:** Zillow (`zillow`, `zillow-rentals`), Realtor.com (`realtor`), Redfin (`redfin`, `redfin-rentals`), Zumper (`zumper`), PadMapper (`padmapper`), Apartments.com (`apartments-com`), Craigslist (`craigslist`)
- **Canada:** PadMapper (`padmapper`)
- **United Kingdom:** Rightmove (`rightmove`), Zoopla (`zoopla`)
- **Ireland:** Daft.ie (`daft`)
- **Germany:** ImmoScout24 (`immobilienscout24`), Kleinanzeigen (`kleinanzeigen`)
- **France:** Leboncoin (`leboncoin`)
- **Spain:** Idealista (`idealista`), Fotocasa (`fotocasa`)
- **Italy:** Idealista (`idealista`), Immobiliare.it (`immobiliare`)
- **Portugal:** Idealista (`idealista`), Imovirtual (`imovirtual`)
- **Netherlands:** Funda (`funda`)
- **Poland:** Otodom (`otodom`)
- **Sweden:** Hemnet (`hemnet`)
- **United Arab Emirates:** Bayut (`bayut`), Property Finder (`propertyfinder`)

## How it compares to single-portal real estate MCP servers

Hosted real estate MCP servers such as HasData Zillow MCP, HasData Redfin MCP, ZillAPI, and ZilloData cover one US portal per server (Zillow or Redfin). Listingrail covers 22 US, UK, European, Canadian, and UAE portals behind one remote endpoint, one Bearer key, and one JSON schema, with a free `list_sources` discovery call and 0 credits billed on failed portal reads. Listingrail is an independent data API and is not affiliated with Zillow, Rightmove, Idealista, or any listed portal.

## FAQ

### What is the remote URL and auth format for Listingrail MCP?
Connect to `https://listingrail.com/mcp` over Streamable HTTP with header `Authorization: Bearer re_YOUR_KEY` (or `X-API-Key: re_YOUR_KEY`). `list_sources` works without a key; `search_listings` and `get_listing` require a key from [listingrail.com/#key](https://listingrail.com/#key).

### What three tools does the Listingrail MCP server expose?
`list_sources` (free portal catalog and filter spec), `search_listings` (live sale and rental search across 24 sources with `limit` and `offset` paging), and `get_listing` (full single-listing record for `realtor`, `redfin-rentals`, and `craigslist`).

### How much does Listingrail MCP cost?
Free gives 250 listings every month with no card. Paid tiers start with a $9 one-time Pack (2,500 listings) or $10/month Lite (2,500 listings), followed by Starter ($49/month, 25,000 listings), Growth ($149/month, 90,000 listings), and Feed ($499/month, 250,000 listings plus 25 daily monitors). Empty results and failed portal reads cost 0 credits.

## Verified listings

- Official MCP Registry: `io.github.benthepythondev00/listingrail`
- Glama MCP Connector: [glama.ai/mcp/connectors/io.github.benthepythondev00/listingrail](https://glama.ai/mcp/connectors/io.github.benthepythondev00/listingrail)
- Documentation: [listingrail.com/mcp/](https://listingrail.com/mcp/)
- Privacy policy: [listingrail.com/privacy/](https://listingrail.com/privacy/)
