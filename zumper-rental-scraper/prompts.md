# Example prompts for Zumper Scraper: Rental Listings & Rent Drop Monitor MCP

1. **Search apartments in Austin under $2,000:**
   > Use `search_zumper_rentals` for `locations: ["austin-tx"]`, `propertyType: "apartments-for-rent"`, `maxPrice: 2000`, `maxListings: 10`, and list name, neighborhood, rent range, phone, pet policy, and URL.

2. **Monitor rent drops without paying for unchanged rows:**
   > Call `monitor_zumper_rent_drops` for `locations: ["austin-tx", "denver-co"]`, `monitorId: "sunbelt-1br-drops"`, `onlyPriceDrops: true`, `firstRunMode: "seedOnly"`, and summarize any listings with `price_change_amount < 0`.

3. **Find high-scoring pet-friendly rental leads with phone numbers:**
   > Call `find_top_zumper_leads` for `locations: ["san-francisco-ca"]`, `minLeadScore: 70`, `requirePhone: true`, `petFriendlyOnly: true`, and return the top 5 properties.

4. **Benchmark multi-city asking rents:**
   > Call `summarize_zumper_market` for `locations: ["austin-tx", "miami-fl"]`, `maxListings: 20`, and report min, median, and max asking rent plus phone and pet-friendly shares.
