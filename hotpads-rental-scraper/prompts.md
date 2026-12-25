# Ready-to-run prompts for Hotpads Scraper MCP

1. **San Francisco newest 1-2BR apartments:**
   "Use `search_hotpads_rentals` to fetch the 10 newest 1-2 bedroom apartments in `san-francisco-ca` between $2,500 and $5,000 that allow dogs and cats."

2. **High-scoring verified leads with phone numbers:**
   "Run `find_top_hotpads_leads` for `austin-tx` apartments with `minLeadScore: 60`, `verifiedOnly: true`, and `requirePhone: true`. Return a table of building name, address, rent range, units available, phone, and URL."

3. **Direct URL detail enrichment (pet fees + schools):**
   "Call `get_hotpads_listing_details` on `https://hotpads.com/the-landing-san-francisco-ca-94107-247c6u5/pad` and summarize the pet policy, earliest move-in date, nearby schools, and amenities."

4. **City rent benchmark snapshot:**
   "Use `summarize_hotpads_market` for `chicago-il` houses for rent (`houses-for-rent`) up to $4,000/mo and report median rent, total available units, verified percentage, and top 5 leads."
