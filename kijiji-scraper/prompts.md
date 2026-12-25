# Example Prompts for Kijiji Scraper MCP

Use these prompts in Claude Desktop, Claude Code, Cursor, VS Code, Windsurf, or Codex after connecting either the Apify Hosted MCP endpoint (`https://mcp.apify.com/?actors=benthepythondev/kijiji-scraper`) or the local MIT stdio server.

## 1. Search Toronto Apartments & Condos
> Use `search_kijiji_listings` on `https://www.kijiji.ca/b-apartments-condos/city-of-toronto/c37l1700273` with `maxResults: 20` and `maxPages: 1`. Return a table with title, CAD price, bedrooms, unit type, address, and URL.

## 2. Find Pet-Friendly Rentals with Heat Included Under $2,200 CAD
> Call `filter_kijiji_rentals` on `https://www.kijiji.ca/b-apartments-condos/city-of-toronto/c37l1700273` with `maxPriceCad: 2200`, `minBedrooms: 1`, `petFriendlyOnly: true`, `requiredUtilities: ["heat"]`, and `excludeTopAds: true`. Sort by lowest CAD price first.

## 3. Source Direct For-Rent-By-Owner (FSBO) Landlord Leads
> Call `find_kijiji_fsbo_leads` on `https://www.kijiji.ca/b-apartments-condos/city-of-toronto/c37l1700273` with `forRentBy: "ownr"`, `minImages: 5`, and `requireCoordinates: true`. Return poster_id, address, bedrooms, CAD price, and activation_date.

## 4. Benchmark a Canadian Rental Market
> Call `summarize_kijiji_market` on `https://www.kijiji.ca/b-apartments-condos/city-of-toronto/c37l1700273` with `maxResults: 50` and `maxTotalChargeUsd: 0.25`. Report the median CAD rent, FSBO share, pet-friendly share, and utility-included breakdown.
