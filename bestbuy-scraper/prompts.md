# Ready-to-Paste AI Assistant Prompts

Use these prompts in Claude Desktop, Claude Code, Cursor, VS Code, Windsurf, Codex CLI, or ChatGPT after connecting the Best Buy Scraper MCP server.

## 1. Find On-Sale Laptops Under $700

```text
Use search_bestbuy_products to find up to 15 Best Buy laptops on sale under $700 with a minimum rating of 4.4, sorted by priceLow. Return a table with skuId, brand, title, price, originalPrice, savingsPercent, and url.
```

## 2. Check Lowest Open-Box Offers for a SKU Watchlist

```text
Use get_bestbuy_product_details with openBoxOnly: true on these Best Buy URLs:
- https://www.bestbuy.com/product/lenovo-ideapad-slim-3i-15-6-full-hd-laptop-intel-processor-n150-2024-8gb-memory-128gb-storage-arctic-grey/JJGH3R7P6C/sku/6668412
- https://www.bestbuy.com/product/hp-14-laptop-intel-n150-processor-2025-4gb-memory-128gb-storage-natural-silver/JJGW3FGFPZ/sku/6667474
Compare the open-box price against originalPrice and highlight the condition code.
```

## 3. Run a Stateful Open-Box Price Drop Monitor

```text
Use monitor_bestbuy_price_changes with mode "direct_urls", monitorId "open-box-price-watch", openBoxOnly true, and firstRunMode "seedOnly" on my saved laptop URLs. Report any SKU where change_type is "price_changed" along with previous_price, price, price_change_amount, and price_change_percent.
```

## 4. Summarize Category Discounts and Brand Mix

```text
Use summarize_bestbuy_deals for searchQuery "gaming laptop", onSaleOnly true, maxProducts 25, maxTotalChargeUsd 0.15. Summarize the median price, average savings percent, brand distribution, and the top 5 highest-discount SKUs.
```
