# Listing research: TarifaOficio USA (Official MCP Registry)

Date: 2026-12-24
Store: Official MCP Registry (io.github.benthepythondev00/tarifaoficio)

## Search terms
- contractor: not found of 90 (registry search matched names and descriptions of other entries; ours was absent)
- pricing: not found of 100 (page capped at 100 entries)
- estimate: not found of 82
- bilingual: not found of 3
- tarifaoficio: rank before: #1 of 1
- tarifa: rank before: #2 of 2

## Rivals
- [EstimateKit](https://registry.modelcontextprotocol.io/v0.1/servers/com.estimatekit%2Festimatekit/versions/latest): "Quotes, jobs and invoices for HVAC, plumbing and electrical shops. Drafts good-better-best quotes."; price: not shown on registry; leads with HVAC, plumbing and electrical quoting flows.
- [MyAIContractor](https://registry.modelcontextprotocol.io/v0.1/servers/org.myaicontractor%2Fmyaicontractor/versions/latest): "Describe your project -> starter budget and shopping list -> optional photo refinements. Free / Starte" (registry text truncated); price: free tier named in description; leads with consumer remodel budgets.
- [AI Front Desk Helper: home service pros](https://registry.modelcontextprotocol.io/v0.1/servers/com.aifrontdeskhelper%2Fhome-services/versions/latest): "Find and book local home-service pros: starting prices and open estimate times."; price: not shown on registry; leads with booking local pros.
- [Contractor Quote Check](https://registry.modelcontextprotocol.io/v0.1/servers/com.checkmycontractorquote%2Fcontractor-quote-check/versions/latest): "Check contractor quotes for red flags and pricing risks. Free scan, paid reports, RFP tools."; price: free scan, paid reports; leads with homeowner quote-risk review.

## Applied
- Title: TarifaOficio USA - Home Services Pricing & Bilingual Quotes MCP (unchanged)
- Headline: Free keyless MCP for US contractor rates and ES/EN quote drafts across 50 states and 10 trades.
- Description: the same 95-character description at version 1.0.1; websiteUrl https://tarifa.listingrail.com/mcp and the streamable-http remote stay unchanged; no upsell links.
- Why: the old 90-character description did not say free, keyless, MCP or US contractor rates; the new one fits the 100-character Registry limit and names the buyer terms first.

## Feature baseline
- Remote streamable-http MCP endpoint: baseline (4 of 4 rivals); ours: yes, tested by live initialize and tools/list at https://tarifa.listingrail.com/mcp
- Keyless free read-only tools: differentiator (0 of 4 rivals describe keyless free MCP tools); ours: yes, tested by unauthenticated tools/list
- 50 states x 10 trades pricing coverage: differentiator (0 of 4 rivals); ours: yes, tested by live list_trades_and_states
- Bilingual ES/EN quote drafts: differentiator (0 of 4 rivals); ours: yes, tested by live generate_bilingual_quote_draft tool
- Public website URL on the Registry entry: baseline (3 of 4 rivals); ours: yes, websiteUrl https://tarifa.listingrail.com/mcp

## AI search (GEO/AEO)
- What is a free keyless MCP server for US contractor pricing?: answered by the Registry description and https://tarifa.listingrail.com/mcp
- Does it cover all 50 US states and 10 trades?: answered by "50 states and 10 trades" in the Registry description and live list_trades_and_states
- Can an AI assistant draft an English/Spanish contractor quote?: answered by "ES/EN quote drafts" in the Registry description and generate_bilingual_quote_draft
- What does TarifaOficio USA cost?: answered by "Free keyless MCP" in the Registry description and the live /mcp page

## Rank after live
(day 7 and day 30 reads are appended here by the engine)
