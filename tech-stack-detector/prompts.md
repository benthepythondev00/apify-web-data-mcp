# Example Prompts for Tech Stack Detector MCP

1. **Full technographic profile for a prospect list:**
   "Run `detect_tech_stack` on `stripe.com`, `vercel.com`, `allbirds.com`, and `notion.so` with `includeDns: true`. Show a table of domain, CMS or e-commerce platform, frontend frameworks, CDN/hosting, email provider, and technology count."

2. **B2B email provider and DNS SaaS qualification:**
   "Call `lookup_email_and_saas_dns` on `stripe.com`, `vercel.com`, and `allbirds.com`. Tell me which companies use Google Workspace vs Microsoft 365 and which SaaS tools are verified in their DNS TXT records."

3. **Filter outbound prospects by target technology:**
   "Run `filter_domains_by_tech` on my prospect list with `requiredTechnologies: ['Shopify', 'Microsoft 365']` and `matchMode: 'all'`, or find SaaS accounts running `HubSpot` and `Intercom`."

4. **Market share and stack adoption report:**
   "Run `summarize_tech_adoption` on this list of 50 domains and report the top detected technologies, email provider breakdown, hosting/CDN share, and average technology count per site."

5. **Scheduled competitor tech-stack diff monitoring:**
   "Call `monitor_tech_stack_changes` on `['stripe.com', 'vercel.com', 'shopify.com']` with `monitorId: 'competitor-stack-weekly'` and `firstRunMode: 'seedOnly'` on day one, then re-run weekly to list only `new`, `stack_changed`, or `details_changed` websites."
