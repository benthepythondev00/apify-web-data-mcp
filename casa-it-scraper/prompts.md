# Ready-to-use prompts for Casa.it Scraper MCP

Copy and paste these prompts into Claude Desktop, Claude Code, Cursor, Windsurf, VS Code, or ChatGPT once the MCP server is connected.

## 1. City market benchmark (EUR and EUR/sqm)
> Use `summarize_casa_it_market` for `locations: ["milano"]`, `channel: "sale"`, `maxResults: 20`. Report the median asking price in EUR, median EUR per square meter, auction share, top zones, and top 5 active agencies.

## 2. Agency lead list with verified phone numbers
> Use `find_casa_it_agency_leads` for `locations: ["milano", "torino"]`, `channel: "sale"`, `requirePhone: true`, `excludeAuctions: true`, `maxResults: 15`. Return a table with agency name, phone number, office address, zone, asking price, and listing URL.

## 3. Single-property detail enrichment
> Use `get_casa_it_listing_details` on `["https://www.casa.it/immobili/55508816/", "https://www.casa.it/immobili/55510786/"]`. Compare price per square meter, monthly condo fees, energy class, floor, and agency website.

## 4. Rental search from a filtered Casa.it URL
> Use `search_casa_it_listings` with `searchUrls: ["https://www.casa.it/affitto/residenziale/roma/"]`, `channel: "rent"`, `maxResults: 15`, `maxTotalChargeUsd: 0.25`. Summarize average monthly rent by district and list the top 5 apartments by square meters per euro.
