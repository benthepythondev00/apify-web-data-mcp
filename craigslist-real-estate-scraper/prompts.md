# Example Prompts for Craigslist Real Estate Scraper MCP

1. **FSBO deal sourcing:** "Use `find_fsbo_and_underpriced_deals` on `city: "austin"`, `category: "rea"`, `listingType: "owner"`, `byOwnerOnly: true`, `minLeadScore: 70`, `maxListings: 25`. Return a table with title, price, beds, sqft, neighborhood, lead score, and URL."
2. **Rental market benchmarking:** "Run `summarize_craigslist_market` for `city: "sfbay"`, `category: "apa"`, `minBedrooms: 2`, `maxListings: 30`, and report min/median/max rent, FSBO share, and the top 5 leads."
3. **Underpriced apartment hunt:** "Call `find_fsbo_and_underpriced_deals` for `city: "newyork"`, `category: "apa"`, `maxPrice: 3500`, `maxPriceVsMedianPct: -10`, `excludePossibleScams: true`, and list only deals with contact info available."
4. **Removed-listing audit:** "Use `check_craigslist_listing_urls` on these 5 Craigslist URLs and tell me which ones are still live vs removed (`isDeleted` and `removedReason`)."
5. **Stateful new-listing monitor:** "Call `search_craigslist_listings` for `city: "seattle"`, `category: "apa"`, `onlyNew: true`, `trackPriceDrops: true`, `monitorId: "seattle-2br-watch"`, `minBedrooms: 2`, `maxListings: 20` and summarize any newly posted listings or price drops."
