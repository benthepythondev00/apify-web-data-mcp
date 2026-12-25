# Example Prompts for Google Maps Business Leads MCP

Copy and paste these prompts into Claude Desktop, Claude Code, Cursor, VS Code, Windsurf, or Codex CLI once connected.

## 1. Local B2B Lead List with Website Emails
> Use `search_google_maps_leads` to find 25 commercial insurance agencies in Los Angeles, CA with `scrapeContacts: true` and `minRating: 4.5`. Return a markdown table with name, phone, website, primary_email, rating, review_count, and lead_score.

## 2. Agency Prospects Without a Website
> Use `find_businesses_without_website` for query "plumber" in "Denver, CO" with `minRating: 4.5`, `minReviews: 25`, and `maxResults: 30`. Rank the top 10 prospects by review_count and include their phone numbers and Google Maps URLs.

## 3. Enrich Known Place IDs with Full Details and Emails
> Use `enrich_google_maps_places` on `["ChIJPzVvqiC_woARusGYd1kB9yo", "ChIJ1TqqN1S_woARK77thRNiTyI"]` with `scrapeContacts: true` and `includeReviews: true`. Summarize each business's primary email, social profiles, and top review themes.

## 4. City Market Overview
> Use `summarize_local_market` for query "dentist" in "Austin, TX" with `maxResults: 100` and `maxTotalChargeUsd: 0.50`. Report average rating, website coverage percentage, phone coverage percentage, top categories, and the top 5 leads.
