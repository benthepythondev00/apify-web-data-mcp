---
date: 2026-12-21
job: job_ba2d2a1a51fd4bdf
repo: apify-web-data-mcp
kind: storefront
---
Staged the AllMCPs (allmcps-socialblade-creator-stats) submission kit for SocialBlade Creator Stats: verified live that it is not listed (browse?q=socialblade = 30 fuzzy, none ours), read the live submit form and the submit_mcp_server schema on https://allmcps.com/api/mcp, and wrote paste-ready values (Social Media category, 148-char creator-first description, hosted endpoint, 5 tags, live MCPize pricing). Nothing submitted yet: AllMCPs requires a contact email for the approval/claim link and none is held, so the ship step asks Ben for the exact inbox.
Files: socialblade-creator-stats/allmcps/kit.json, socialblade-creator-stats/allmcps/SUBMISSION.md, socialblade-creator-stats/allmcps/docs/listing-research.md, socialblade-creator-stats/allmcps/docs/launch-plan.md, socialblade-creator-stats/allmcps/evidence/premise-2026-12-21.txt, tests/test_allmcps_listing.py, changes/job_ba2d2a1a51fd4bdf.md
Deploy: not deployed (staged kit only; submission happens at ship after Ben's approval and email)
Blocker: contact email for AllMCPs approval/claim link not held anywhere (needs_ben at ship)
Next: slot approval, then submit once via submit_mcp_server, read back anonymously, record listingStatus/publicUrl separately
