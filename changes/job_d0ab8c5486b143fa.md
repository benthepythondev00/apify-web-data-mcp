---
date: 2026-12-04
job: job_d0ab8c5486b143fa
repo: apify-web-data-mcp
kind: portfolio
---
Read the live MCPize listing and gateway back (tags, x402, per-tool caps, FAQ, one real get_creator_stats call) and fixed the listing sample that still showed the pre-2026-11-27 full record instead of the compact row the gateway returns, plus a stale 4-40 s timing and a wrong per-call cap in the FAQ; added the live Glama connector block the repo copy lacked.
Files: socialblade-creator-stats/mcpize-listing.json, socialblade-creator-stats/evidence/live-readback-2026-12-04.txt, tests/test_listing_seo.py, changes/job_d0ab8c5486b143fa.md
Deploy: after merge, scripts/update_mcpize_listing.py patches the live MCPize record (server_id 800da252-caf8-4dff-ad05-5ea9848a2e7b) and the page is read back.
Blocker: none for the listing. vnt_370533496e114dbd still resolves to products=[] in the engine: no row in `products` carries the listing URL or the apify-web-data-mcp repo, and MCPize sync only writes store_twins.
Next: engine follow-up to register live MCPize listings as products so the venture is not read as an unbuilt idea.
