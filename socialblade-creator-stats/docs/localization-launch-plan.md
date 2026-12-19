# Localization launch week: SocialBlade Creator Stats (MCPize + GitHub)

Date: 2026-12-19

## Day 1
- Merge the localization pack: 6 locale source files, 6 localized store listing payloads, 6 landing pages, 6 LLM summaries, 6 JSON-LD files and the hreflang map under `socialblade-creator-stats/i18n/` (engine job).
- Product README and root `llms.txt` link every locale so GitHub, Glama mirrors and AI crawlers discover the translated pages (engine job).
- Verify live GitHub pages answer HTTP 200 for each locale and that `python3 scripts/socialblade_i18n.py --check` and `python3 -m unittest tests.test_socialblade_i18n` pass on main (engine job).
- Keep the English MCPize listing untouched so existing #1 ranks on `socialblade`, `creator stats`, `influencer`, `influencer vetting` and `creator analytics` stay protected (engine job).

## Day 2-3
- Check whether MCPize exposes per-locale listing fields or a localized search index; if it does, sync `mcpize-listing.<locale>.json` through the existing listing pipeline (engine job).
- Verify the localized landing pages and `llms.<locale>.txt` files are indexed by Google and Bing for their locale terms (read-only check, engine job).
- Drafts only for Ben, never auto-posted: one short German, Spanish, French, Brazilian Portuguese, Japanese and Korean note pointing to the localized page, posted only if Ben approves.

## Day 4-7
- Re-read MCPize search ranks for `socialblade`, `creator stats`, `influencer`, `influencer vetting`, `creator analytics`, `x402`, `pay per call` and `usdc` and confirm no regression on the English listing (engine job).
- Run localized buyer prompts in AI assistants (for example "SocialBlade API Alternative ohne Schlüssel", "estadísticas de creadores YouTube API", "statistiques créateur YouTube API", "estatísticas de criadores YouTube API", "YouTube チャンネル 統計 API", "유튜버 통계 API") and record whether the localized pages are cited (engine job).
- Append day 7 rank reads to `docs/localization-research.md` with the exact term, rank and total (engine job).

## Measure
- MCPize search rank on the five core English terms: stay #1 by day 7 and day 30.
- Localized landing pages returning HTTP 200 and linked from product README and root `llms.txt`: 6 of 6 by day 7.
- Localized pages indexed by Google or Bing for at least one locale query each: 4 of 6 locales by day 30.
- AI assistant citations for the six non-English buyer prompts: at least 1 locale cited by day 30; 0 citations triggers a review of translation keywords and page titles.
- No change to English MCPize listing rank or x402/Free plan facts; any price or quota change updates `i18n/manifest.json` and all 6 locales through the validator.
