# Example Prompts for Upwork Jobs Scraper MCP

1. **Hourly job alert digest:**
   "Search Upwork for `python developer` and `ai agent` jobs posted in the last 6 hours (`postedWithinHours: 6`, `maxJobsPerQuery: 15`) and list each job's title, hourly rate or fixed budget, proposals, client country, total spend, and URL."

2. **Qualified agency lead screening:**
   "Run `find_qualified_client_jobs` for `shopify` with `minClientTotalSpent: 10000`, `minClientRating: 4.5`, `requirePaymentVerified: true`, and `maxProposals: 20`. Rank the top leads by client spend."

3. **Saved Upwork browser search URL:**
   "Call `scrape_upwork_search_urls` on `https://www.upwork.com/nx/search/jobs/?q=n8n+automation&sort=recency` with `maxJobsPerQuery: 20` and summarize the fixed budgets vs hourly ranges."

4. **Skill rate and demand benchmark:**
   "Run `summarize_upwork_market` for `react native` (`maxJobsPerQuery: 50`, `includeClientDetails: true`) and report median hourly rate, median fixed budget, top 10 requested skills, and percentage of payment-verified clients."
