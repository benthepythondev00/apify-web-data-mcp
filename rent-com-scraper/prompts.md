# Example Prompts for Rent.com Scraper MCP

Copy and paste these prompts into Claude Desktop, Claude Code, Cursor, VS Code Copilot, Windsurf, or Codex CLI after connecting the MCP server.

## 1. Find pet-friendly apartments under budget

```text
Use search_rent_com_listings to find up to 15 pet-friendly 1-bedroom apartments in Austin, TX under $2,200/month with maxTotalChargeUsd set to 0.35. Return a table of address, monthly rent, bedrooms, phone, value_score, and URL.
```

## 2. Rank the highest value-score units with phone numbers

```text
Call find_best_value_rent_com_listings for "San Francisco, CA" with propertyType "apartments", maxPrice 3500, minValueScore 55, requirePhone true, and maxListings 20. Show the top 5 units sorted by value_score with price and contact phone.
```

## 3. Enrich specific Rent.com building URLs

```text
Use scrape_rent_com_urls on these Rent.com listing URLs and compare their rent, bathrooms, amenities, and value_score:
- https://www.rent.com/apartment/480-potrero-ave-san-francisco-ca-lc5908010
- https://www.rent.com/apartment/555-ofarrell-street-san-francisco-ca-lc6830231
```

## 4. Generate a city rental market summary

```text
Run summarize_rent_com_market for "Denver, CO" (propertyType "apartments", maxListings 25, maxTotalChargeUsd 0.55) and report min, median, and max monthly rent, average value_score, bedroom mix, and the top 5 best-value listings.
```
