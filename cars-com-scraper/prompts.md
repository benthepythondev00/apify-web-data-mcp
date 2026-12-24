# Ready-to-Run Prompts for Cars.com Scraper MCP

Copy and paste these prompts into Claude Desktop, Claude Code, Cursor, Windsurf, or Codex CLI after connecting the MCP server.

## 1. Arbitrage and Flip Score Scan

> Use `find_top_flip_deals` to scan used Toyota SUVs within 50 miles of ZIP 10001 under $35,000 and 75,000 miles (`maxListings: 25`, `minFlipScore: 60`). Build a ranked markdown table with vehicle title, price, `price_vs_market`, `price_drop_amount`, `days_on_market`, `flip_score`, CARFAX one-owner/clean-title flags, VIN, and dealer phone.

## 2. Local Market Pricing Benchmark

> Run `summarize_vehicle_market` for used Honda Civic listings (`make: "honda"`, `model: "civic"`, `minYear: 2021`, `maxYear: 2024`, `zipCode: "90210"`, `searchRadius: 75`, `maxListings: 40`). Report median price, median mileage, deal rating distribution, average days on market, and the single largest price drop.

## 3. Direct URL and Saved Search Audit

> Call `scrape_cars_com_urls` on this Cars.com filtered search URL and compare every matching vehicle's original list price against its current list price, flagging any car that has sat for more than 60 days with at least a $2,000 drop.

## 4. Wholesale Sourcing Checklist

> Search `search_cars_com_listings` for CPO and used Ford F-150 trucks (`zipCode: "75201"`, `searchRadius: 100`, `dealRating: ["great_deal"]`, `maxListings: 20`). Filter for clean title and no-accident CARFAX highlights and output a dealer outreach sheet with dealer name, rating, review count, location, and phone.
