# x402 30-Day Measurement: `socialblade-creator-stats`

- **Measured at:** 2026-12-25T18:12:35Z
- **Server ID:** `800da252-caf8-4dff-ad05-5ea9848a2e7b`
- **Test window:** 2026-11-22 to 2026-12-22 (baseline: 0 rows)
- **Verdict:** **PASS**
- **Paid external calls in 30-day window (2026-11-22..2026-12-22):** 5 ($0.05 USDC verified on Base)
- **Cumulative paid external calls (through 2026-12-25):** 6 ($0.06 USDC verified on Base)
- **Self-payments excluded:** 0
- **Platform fee:** 20% (revenue_share_pct: 80%, within <=20% gate: True)
- **Recipient Base USDC wallet (`0x1d81B741e44992570671B118cFc03775880D9197`):** `60000` atomic ($0.060000 USDC)

## Verified on-chain x402 settlements (Base mainnet)

| Date (UTC) | Window | Tool | Amount (USDC) | Payer | Block | Tx Hash | Verified |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-12-13T21:07:23.052+00:00 | 30d window | `get_top_creators` | $0.01 | `0x679ecDA12E6a1f9fbE16Dd91f73C43b86A1F54b2` | 70028337 | `0x4ccc4a576069...` | yes |
| 2026-12-15T21:04:13.308+00:00 | 30d window | `get_top_creators` | $0.01 | `0x679ecDA12E6a1f9fbE16Dd91f73C43b86A1F54b2` | 70891388 | `0x9a2b1df45191...` | yes |
| 2026-12-17T21:02:28.445+00:00 | 30d window | `get_top_creators` | $0.01 | `0x679ecDA12E6a1f9fbE16Dd91f73C43b86A1F54b2` | 71754864 | `0x577bc515a379...` | yes |
| 2026-12-19T21:01:45.828+00:00 | 30d window | `get_top_creators` | $0.01 | `0x679ecDA12E6a1f9fbE16Dd91f73C43b86A1F54b2` | 72618650 | `0xa066f3b5c695...` | yes |
| 2026-12-21T21:03:25.991+00:00 | 30d window | `get_top_creators` | $0.01 | `0x679ecDA12E6a1f9fbE16Dd91f73C43b86A1F54b2` | 73483151 | `0xaa7cc7d8fb95...` | yes |
| 2026-12-23T20:58:15.794+00:00 | post-window | `get_top_creators` | $0.01 | `0x679ecDA12E6a1f9fbE16Dd91f73C43b86A1F54b2` | 74345600 | `0x60a40a633ecc...` | yes |

## Source endpoints verified

- MCPize REST: `https://be.mcpize.com/rest/v1/x402_payments?server_id=eq.800da252-caf8-4dff-ad05-5ea9848a2e7b`
- Base RPC: `https://mainnet.base.org` (`eth_getTransactionReceipt` + `eth_call` `balanceOf` on USDC `0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913`)
