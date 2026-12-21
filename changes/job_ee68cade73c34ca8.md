---
date: 2026-12-21
job: job_ee68cade73c34ca8
repo: apify-web-data-mcp
kind: storefront
---
Staged the mcp.tc submission kit for SocialBlade Creator Stats: verified the server is not listed on mcp.tc (0 of 2,657 for socialblade), the hosted endpoint is live (18 tools, keyless x402 $0.01), and the submit form needs no account.
Files: socialblade-creator-stats/mpctc/kit.json, socialblade-creator-stats/mpctc/docs/listing-research.md, socialblade-creator-stats/mpctc/docs/launch-plan.md, socialblade-creator-stats/mpctc/docs/submission.md, socialblade-creator-stats/mpctc/evidence/premise-2026-12-21.txt, tests/test_mpctc_listing.py
Deploy: not deployed (submission after the ship slot)
Blocker: none; waiting on the slot decision for the new listing
Next: after ship, POST the form at https://mcp.tc/submit with kit.json url+note, record the status page, then verify the public https://mcp.tc/i/<slug> page anonymously and keep staged/submitted/pending_review/verified_public separate.
