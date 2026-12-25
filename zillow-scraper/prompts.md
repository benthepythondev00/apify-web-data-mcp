# Ready-to-use MCP Prompts for Zillow Search Scraper

Copy these prompts into Claude Desktop, Claude Code, Cursor, VS Code Copilot, Windsurf, or Codex CLI after connecting `apify-zillow-scraper-mcp`.

## 1. Daily new listings scan

> Use `search_zillow_homes` to find up to 20 single-family houses and townhomes for sale in `["Austin, TX"]` under `$450,000` with at least 3 bedrooms listed in the last 7 days (`daysOnZillow: "7"`). Return a markdown table with address, ZIP, price, beds/baths, livingArea, daysOnZillow, brokerName, and Zillow URL.

## 2. Undervalued and stale listing deal finder

> Use `find_zillow_deals` on `["78754", "78747", "78748"]` with `maxResults: 25`, `maxPricePerSqft: 220`, and `belowTaxAssessedOnly: true`. Rank the best deals by price per square foot and highlight any home on Zillow for more than 30 days.

## 3. Sold comps underwriting snapshot

> Use `summarize_zillow_market` on `["Chicago, IL"]` with `listingType: "sold"`, `daysOnZillow: "30"`, `homeTypes: ["houses", "townhomes"]`, and `maxResults: 50`. Report median sale price, median price per sqft, ZIP distribution, and the 5 lowest price-per-sqft sales.

## 4. Direct property enrichment by ZPID or address

> Use `lookup_zillow_properties` for `["64737798", "29506918"]` to pull full property details including listing agent name and phone, MLS ID, year built, price history, tax history, and nearby schools.
