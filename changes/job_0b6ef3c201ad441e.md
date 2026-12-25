---
date: 2026-12-25
job: job_0b6ef3c201ad441e
repo: apify-web-data-mcp
kind: venture_build
---
Built idempotent MCPize native x402 rollout script (`scripts/rollout_x402.py`) and extended `scripts/measure_x402_payments.py` with `--all-servers` for the 30-day portfolio readout after `socialblade-creator-stats` passed its 30-day x402 test (5 external paid calls in window, 6 cumulative, $0.06 USDC on Base).
Dry-run discovered tools on 48/48 remaining active MCPize servers (0 errors) in priority order (`reddit-posts-search-comments`, `jobs-data-intelligence`, then subscribers desc) and verified HTTP 402 Base USDC challenges on 5/5 already-enabled servers (`ad-library-intelligence`, `socialblade-creator-stats`, `business-open-data-crypto`, `more-tools-3`, `reddit-buying-intent-radar`).
Files: scripts/rollout_x402.py, scripts/measure_x402_payments.py, tests/test_x402_rollout.py, tests/contract/test_x402_rollout_contract.py, changes/job_0b6ef3c201ad441e.md
Deploy: after merge, run `python3 scripts/rollout_x402.py --apply --verify-existing` to enable native x402 ($0.01 USDC on Base to `0x1d81B741e44992570671B118cFc03775880D9197`) alongside existing subscription tiers on all 48 remaining active servers and verify HTTP 402 across all 53/53 servers.
Blocker: none
Next: Measure `x402_payments` across all 53 active MCPize servers on 2027-01-24 via `python3 scripts/measure_x402_payments.py --all-servers --window-start 2026-12-25 --window-end 2027-01-24`.
