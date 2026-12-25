# Copy-Paste Prompts for eBay Scraper MCP

Use these prompts in Claude Desktop, Claude Code, Cursor, VS Code, Windsurf, Codex CLI, or ChatGPT once connected to `apify-ebay-scraper-mcp` or `https://mcp.apify.com/?actors=benthepythondev/ebay-scraper`.

## 1. Price comparison and landed cost check
> Use `search_ebay_listings` to search for "nike air max" on `EBAY_US` sorted by `price_asc` with `maxResults: 25`. List the 5 cheapest listings with item price, shipping cost, landed total, condition, seller username, and feedback percentage.

## 2. Newly listed reseller sourcing
> Use `find_ebay_newly_listed` for `searchQueries: ["iphone 15 pro", "macbook air m3"]` on `EBAY_US` with `condition: "used"` and `maxResults: 30`. Flag items from sellers with at least 98% feedback and 100+ feedback score.

## 3. High-trust discounted deal filter
> Use `filter_ebay_deals` to search "lego star wars" on `EBAY_GB` with `condition: "new"`, `maxTotalPrice: 120`, `minDiscountPct: 5`, and `minSellerFeedbackPct: 98.5`. Return a markdown table of matching deals with discount percentage and listing URL.

## 4. Cross-market price benchmark
> Use `summarize_ebay_market` on "sony wh-1000xm5" for `EBAY_US` (`maxResults: 50`, `condition: "new"`) and report the median landed price, average shipping cost, discounted listing count, and the 5 lowest-landed-cost offers.
