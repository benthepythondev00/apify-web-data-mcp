# Copy-Paste Agent Prompts for Kleinanzeigen Immobilien Scraper MCP

Use these prompts in Claude Desktop, Claude Code, Cursor, VS Code, Windsurf, Codex CLI, or OpenAI Agents after connecting either the Hosted Apify MCP endpoint or the local MIT stdio server.

## 1. Private-landlord apartment search in Berlin

> Use `find_german_properties_with_filters` with `offerType="rent-apartment"`, `locationCode="berlin"`, `minRooms=2`, `maxPrice=1800`, `privateOnly=true`, and `maxResults=20`. Return a table with title, PLZ, city, rooms, living_space_sqm, cold_rent_eur, warm_rent_eur, EUR per m2, seller_name, and listing URL.

## 2. Undervalued rent-per-sqm deal screen

> Use `find_german_properties_with_filters` with `offerType="rent-apartment"`, `locationCode="10405"`, `radiusKm=10`, `minSqm=50`, `maxRentPerSqmEur=20`, and `maxResults=30`. Sort the matching apartments from lowest cold rent per m2 to highest and highlight listings marked "Von Privat".

## 3. Munich or Hamburg rent market benchmark

> Use `summarize_german_property_market` with `offerType="rent-apartment"`, `locationCode="muenchen"`, `radiusKm=15`, and `maxResults=40`. Report total listings, private vs commercial landlord share, average cold rent, average warm rent, average cold rent per m2, property type mix, and top PLZ/city areas.

## 4. Scrape a custom browser-filtered Kleinanzeigen search URL

> Use `scrape_kleinanzeigen_property_urls` on `["https://www.kleinanzeigen.de/s-wohnung-mieten/berlin/c203l3331"]` with `fetchDetails=true`, `maxResults=15`, and `maxTotalChargeUsd=0.25`. Return each property's ad_id, title, rooms, living_space_sqm, cold_rent_eur, warm_rent_eur, deposit_eur, available_from, and URL.
