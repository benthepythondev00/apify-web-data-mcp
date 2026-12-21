# Launch week: SocialBlade Creator Stats (MCPHubs)

Date: 2026-12-21

## Day 1
- After Ben's one-time MCPHubs sign-in, the engine opens https://www.mcphubs.ai/submit, fills the staged kit values from socialblade-creator-stats/mcphubs/kit.json, uploads socialblade-creator-stats/icon.png and presses Submit for Review (engine job, no fee).
- Keep status pending_review; do not resubmit while pending.

## Day 2-3
- Check for the MCPHubs review email and read the pending record back anonymously (Firestore pending_servers, no cookies).
- After approval, verify the public page at https://www.mcphubs.ai/servers/<id> with HTTP 200 and the exact title, description, tags, icon and website link; record the publicUrl.
- Record the MCPHubs search rank for socialblade, creator stats, influencer, youtube analytics, youtube and tiktok.

## Day 4-7
- Add the verified public MCPHubs page to the MCPize listing and repository docs in a separate listing-update job only after the anonymous read-back passes.
- Draft one short note for Ben's review only (never posted automatically) in creator-marketing communities where rivals are discussed.

## Measure
- Public listing verified anonymously: 1 of 1 within 14 days of submission; if still pending at day 14, send a support request to support@mcphubs.ai.
- MCPHubs rank for socialblade, creator stats and influencer: top 10 once indexed.
- Referral visits to the MCPize listing with utm_source=mcphubs and mcphubs.ai referrer: pass at 5 or more in 30 days; 0 visits at day 30 stops further MCPHubs work without a resubmit.
- First useful use (real get_creator_stats response) and paid use (x402 payment or MCPize plan) recorded separately from referral visits.
