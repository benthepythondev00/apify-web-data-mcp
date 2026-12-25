# Ready-to-paste Prompts for PadMapper Rental Scraper + Rent Change Monitor MCP

Use these prompts directly in Claude Desktop, Claude Code, Cursor, VS Code Copilot, Windsurf, or Codex after connecting the MCP server.

## 1. Multi-city apartment search
> Use `search_padmapper_rentals` to fetch 15 apartments in `["austin-tx", "denver-co"]` priced between `$1800` and `$3200` with `minBeds: 1` and `maxTotalChargeUsd: 0.2`. Summarize the best value options by neighborhood.

## 2. Stateful rent-change monitoring
> Call `monitor_padmapper_rent_changes` for `locations: ["san-francisco-ca"]`, `propertyType: "apartments"`, `maxPrice: 4000`, `monitorId: "sf-under-4k-watch"`, and `firstRunMode: "emitAll"`. Highlight any listings with `change_type: "price_changed"` where `price_change_amount < 0`.

## 3. Pet-friendly lead sourcing with phone numbers
> Run `find_top_padmapper_leads` on `locations: ["toronto-on"]` with `petFriendlyOnly: true`, `requirePhone: true`, `minLeadScore: 35`, and `maxListings: 25`. Return a table with building name, neighborhood, monthly rent, phone, brokerage, and PadMapper URL.

## 4. Market rent benchmark across neighborhoods
> Use `summarize_padmapper_market` on `locations: ["san-francisco-ca"]` with `maxListings: 30` and report min, median, and max monthly rent, phone coverage percentage, pet-friendly share, and top 5 leads.
