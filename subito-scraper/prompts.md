# Prompt library for Subito Scraper MCP

Copy and paste these prompts into Claude Desktop, Claude Code, Cursor, VS Code Copilot, Windsurf, or Codex CLI after connecting `apify-subito-scraper`.

## 1. Real estate price and EUR/sqm screen

```text
Use search_subito_listings with query "appartamento", type "s", and maxResults 20.
List the 10 lowest-priced apartments with title, price_eur, size, rooms, town, region, is_company, and url.
```

## 2. Agency vs private seller lead list

```text
Use find_subito_seller_leads with query "appartamento", sellerType "company", maxResults 30, and maxPriceEur 250000.
Group the results by region and list advertiser_name, advertiser_phone, price_eur, size, town, and url.
```

## 3. Private owner outreach screen

```text
Use find_subito_seller_leads with query "appartamento", sellerType "private", minSizeSqm 70, and maxResults 30.
Highlight listings that mention direct private sale and include price_eur, price_per_sqm_eur, town, and url.
```

## 4. Used car or electronics market benchmark

```text
Use summarize_subito_market with query "fiat panda" and maxResults 30.
Report totalListings, companySharePct, priceMinEur, priceMedianEur, priceMaxEur, and the top regions by volume.
```

## 5. Buyer demand from wanted ads

```text
Use search_subito_wanted_ads with query "iphone 15" and maxResults 20.
Summarize what buyers are asking for, their stated budgets, and the most active Italian regions.
```
