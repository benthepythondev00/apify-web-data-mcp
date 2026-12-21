# Listing research: SocialBlade Creator Stats (mcp.tc)

Date: 2026-12-21
Store: mcp.tc

## Search terms
- socialblade: rank before: not found of 2657
- creator stats: rank before: not found of 2657
- influencer: rank before: not found of 2657 (5 results, none is ours)
- youtube: rank before: not found of 2657 (29 results, none is ours)
- youtube analytics: rank before: not found of 2657
- tiktok analytics: rank before: not found of 2657

## Rivals
- [HypeAuditor](https://mcp.tc/i/hypeauditor): Find and vet influencers on Instagram, YouTube and TikTok, and manage HypeAuditor lists, campaigns, media plans and reports from chat; OAuth sign-in with the vendor's own plan (Basic from $299/month billed annually per HypeAuditor's own blog, https://blog.hypeauditor.com/how-much-does-hypeauditor-cost-/ ; not stated on the mcp.tc page); leads with vendor name, OAuth badge and Streamable HTTP connect box.
- [B2B Influencers](https://mcp.tc/i/b2b-influencers): Search B2B creators, newsletters and podcasts, see which brands sponsor them and find published sponsorship prices; no sign-in (no account or key needed; free tier $0, monitoring subscription monthly per https://b2binfluencer.marketing/for-brands/ ); leads with No sign-in badge and the hosted endpoint URL.
- [HandleHaul](https://mcp.tc/i/handlehaul): Fetch public Instagram and TikTok data such as profiles, posts, comments, followers, hashtags and transcripts; needs an API key from the vendor (HandleHaul pricing starts at $49/mo on handlehaul.com/pricing); leads with Needs an API key badge and credit pricing in the description.

## Applied
- Title: SocialBlade Creator Stats (serverInfo name returned by the live endpoint, matching the MCPize listing)
- Headline: Creator analytics for sponsorship vetting: SocialBlade grade, ranks and 15-day history for YouTube, TikTok, Instagram and Twitch, delivered in the server note (mcp.tc generates the listing page from the server card and tools, so no headline field exists on the submit form)
- Description: The 467-character submit note leads with grade, ranks, 15-day history, 7/30-day gains and spike dates, then Free 50/month, Pro $9, Business $29 and keyless x402 $0.01 USDC on Base.
- Why: mcp.tc search matches name, vendor, tagline and tags only. Every rival above puts its access model (no sign-in, OAuth, API key) in the first line after the name. Ours is the only no-contract, no-account-required option for SocialBlade history and spike dates, so the note and the server card say keyless x402 in the first sentence. Instagram history limits and structured status rows stay in the generated About text via the server instructions, not invented on mcp.tc.

## Feature baseline
- Hosted Streamable HTTP endpoint shown with a Copy URL connect box: baseline (3 of 3 rivals); ours: yes, tested by tests/test_mpctc_listing.py::test_form_fields_match_live_submit_form
- Access model stated up front on the listing (No sign-in, OAuth sign-in, or Needs an API key): baseline (3 of 3 rivals); ours: yes, tested by tests/test_mpctc_listing.py::test_copy_states_access_model_and_pricing
- Tools list read from the live server and shown on the page: baseline (3 of 3 rivals); ours: yes, tested by tests/test_mpctc_listing.py::test_tools_match_live_server_card (live tools/list returned 18 tools on 2026-12-21)
- Per-call price or plan price visible before connecting: baseline (2 of 3 rivals state it on the page; HypeAuditor defers to its own plan); ours: yes, tested by tests/test_mpctc_listing.py::test_copy_states_access_model_and_pricing
- Keyless pay-per-call without an account or vendor API key: differentiator (none of the 3 rivals offers it; HypeAuditor needs OAuth, HandleHaul needs a paid API key, B2B Influencers is a fixed directory); ours: yes, tested by keyless tools/call returning HTTP 402 with a $0.01 Base USDC challenge on 2026-12-21 (evidence/premise-2026-12-21.txt)
- Structured per-creator status rows (ok, not_tracked, blocked, bad_link) instead of an opaque empty list: differentiator (SocialBlade Apify rivals rated 2.5 stars have opaque empty results; ours returns one row per input); ours: yes, tested by tests/test_mpctc_listing.py::test_copy_states_access_model_and_pricing

## AI search (GEO/AEO)
- How can an AI agent check a YouTube creator's SocialBlade grade and follower history without an API key?: Call https://socialblade-creator-stats.mcpize.run/mcp keyless via x402 ($0.01 USDC on Base per call), or with a free MCPize key (50 calls/month).
- How many creators can one get_creator_stats call check and what does it cost?: Up to 10 profiles per call (YouTube, TikTok, Instagram, Twitch) for one $0.01 USDC x402 payment or one MCPize plan call, Free 50/month, Pro $9/month for 1,234 calls, Business $29/month for 3,977 calls.
- Does it show follower spike dates?: Yes. get_creator_stats returns about 15 days of daily history, 7/30/90-day gains and the dates of unusual jumps, with a spike summary.
- Is Instagram history included?: Instagram returns current numbers and engagement rate without daily history, because SocialBlade shows Instagram history only to logged-in users; those fields return null.
- Who makes SocialBlade Creator Stats?: Ben (benthepythondev00), the same publisher as the MCPize listing at https://mcpize.com/mcp/socialblade-creator-stats and the repository at https://github.com/benthepythondev00/apify-web-data-mcp/tree/main/socialblade-creator-stats.

## Rank after live
(day 7 and day 30 reads are appended here by the engine)
