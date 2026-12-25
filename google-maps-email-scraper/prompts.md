# Example Prompts for Google Maps Email Extractor MCP

Copy and paste these prompts into Claude Desktop, Claude Code, Cursor, VS Code, Windsurf, or Codex CLI once connected.

## 1. Local Business Email List with `requireEmail`
> Use `search_google_maps_emails` to find 25 dentists in Austin, TX with `requireEmail: true`, `minRating: 4.5`, and `maxTotalChargeUsd: 0.25`. Return a markdown table with name, primary_email, email_source, email_confidence, phone, website, and social links.

## 2. Enrich Known Place IDs with Website Emails and Socials
> Use `enrich_places_contacts` on `["ChIJb5gBC-u0RIYRHkntaUcdJGs", "ChIJ74saePXKRIYR6KfRJiV3HJU"]` to pull their published website emails, phone numbers, and social profiles.

## 3. Extract Contacts Directly from Company Websites (No Maps Call)
> Use `extract_website_contacts` on `["https://www.atxfamilydental.com", "https://www.smileaustin.com"]` and list every published email with its source page, confidence score, and linked social profiles.

## 4. Outreach Readiness Summary for a Target City
> Use `summarize_email_outreach_list` for query "steuerberater" in "Berlin, Germany" with `language: "de"`, `countryCode: "de"`, `maxResults: 50`, and `maxTotalChargeUsd: 0.30`. Report email coverage %, average email confidence, email source breakdown, social network counts, and the top 5 outreach-ready leads.
