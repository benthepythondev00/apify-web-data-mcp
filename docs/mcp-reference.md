# Apify Web Data MCP: tool set reference for coding agents

`apify-web-data-mcp` documents remote Model Context Protocol (MCP) tool sets that run Apify Actors for public web data. Point any MCP client at `https://mcp.apify.com/?tools=<actor1>,<actor2>` and the client gets one tool per Actor plus four run helpers. Runs execute on the user's own Apify account and each Actor bills per result or per run at the price shown on its Apify Store page.

Who it is for: developers and coding agents using Claude Code, Claude Desktop, Cursor, VS Code, Codex, OpenCode or any Streamable HTTP MCP client that need web data (Reddit, social media, local business leads, real estate, jobs, Yelp, LinkedIn, company tech stacks) without writing and hosting scrapers.

## Quick start

### Claude Code

```bash
claude mcp add --transport http apify-reddit "https://mcp.apify.com/?tools=benthepythondev/reddit-scraper,benthepythondev/reddit-search-scraper,benthepythondev/reddit-comments-scraper,benthepythondev/reddit-archive-scraper"
```

### Any MCP client (JSON config)

```json
{
  "mcpServers": {
    "apify-web-data": {
      "url": "https://mcp.apify.com/?tools=benthepythondev/reddit-scraper,benthepythondev/reddit-search-scraper,benthepythondev/reddit-comments-scraper,benthepythondev/reddit-archive-scraper"
    }
  }
}
```

The first connection opens Apify's OAuth sign-in page. A client that cannot complete OAuth sends an Apify API token instead:

```json
{
  "mcpServers": {
    "apify-web-data": {
      "url": "https://mcp.apify.com/?tools=benthepythondev/reddit-scraper",
      "headers": {
        "Authorization": "Bearer YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

The `tools` query parameter replaces the server's default tool set. List every Actor you want and nothing else, or use `tools=benthepythondev/<actor-name>` for one Actor. Apify's configurator at [mcp.apify.com](https://mcp.apify.com) generates the same block.

## How a tool call works

1. Call `tools/list` to get the exact tool names and input schemas for the connected tool set.
2. Call `benthepythondev--<actor-slug>` with the Actor's inputs. `waitSecs` accepts 0 to 45 seconds.
3. The Actor tool returns the run record, storage IDs and output links, not the data rows. A finished run looks like this (real call to `benthepythondev--tech-stack-detector` on 2026-12-15):

```json
{
  "runId": "7RmlNlF6I3ZsU3bmg",
  "actorName": "benthepythondev/tech-stack-detector",
  "status": "SUCCEEDED",
  "stats": { "runTimeSecs": 2.926 },
  "storages": {
    "datasets": {
      "default": {
        "id": "KxEl1fSCodA8iTiJd",
        "itemCount": 1,
        "fields": ["url", "domain", "success", "technology_count", "server", "technologies", "categories"]
      }
    }
  },
  "output": {
    "results": "https://api.apify.com/v2/datasets/KxEl1fSCodA8iTiJd/items"
  },
  "summary": "SUCCEEDED in 2.926s. 1 item; 18 fields available.",
  "nextStep": "Use get-dataset-items with datasetId=KxEl1fSCodA8iTiJd and limit (for example 20) to fetch items (1 total)."
}
```

4. Call `get-dataset-items` with `datasetId` (or `runId`) to fetch the rows. Default limit is 20. `clean=true` drops empty fields, `fields` selects columns, and `offset` / `limit` page through larger datasets.

If the run is still going after `waitSecs`, the response says `RUNNING` with the `runId`. Call `get-actor-run` with `waitSecs` to wait, or call `get-dataset-items` after the run finishes.

### Run helper tools

Every tool set includes these four helpers whether or not you ask for them:

| Tool | Arguments | Purpose |
|---|---|---|
| `get-actor-run` | `runId`, `waitSecs` | Run status, storages, output links, summary and nextStep. `waitSecs` 0 to 45, default 30. |
| `get-dataset-items` | `datasetId`, `runId`, `clean`, `offset`, `limit`, `fields`, `omit`, `desc`, `flatten` | Fetch rows from a run's dataset. |
| `get-key-value-store-record` | `keyValueStoreId`, `runId`, `recordKey` | Read one stored record by exact key. |
| `abort-actor-run` | `runId`, `gracefully` | Stop a starting or running run. |

A page over 262144 bytes is returned as an error with a download link, not inline text.

## Tool sets

All endpoints use Streamable HTTP and the same authentication. Actor tool names are `benthepythondev--<actor-slug>`; input lists below are the exact argument names reported by `tools/list` on 2026-12-15.

### Reddit Data

Endpoint: `https://mcp.apify.com/?tools=benthepythondev/reddit-scraper,benthepythondev/reddit-search-scraper,benthepythondev/reddit-comments-scraper,benthepythondev/reddit-archive-scraper`

| Tool | Inputs | Returns |
|---|---|---|
| `benthepythondev--reddit-scraper` | `mode`, `subreddit`, `postUrl`, `username`, `searchQuery`, `searchSubreddit`, `sort`, `timeFilter`, `maxPosts`, `strictMatch`, `deepScrape`, `onlyNew`, `watchName`, `maxComments`, `includeComments`, `commentRows`, `expandMoreComments`, `sinceDate`, `outputFormat`, `includeImages`, `delaySeconds`, `debugMode`, `waitSecs` | Public Reddit posts with full comment threads, nested JSON or one row per comment with depth and path. No login. |
| `benthepythondev--reddit-search-scraper` | `queries`, `subreddits`, `sort`, `timeFilter`, `maxResultsPerQuery`, `strictMatch`, `postedAfter`, `postedBefore`, `minScore`, `minComments`, `includeComments`, `maxCommentsPerPost`, `includeNSFW`, `onlyNew`, `monitorId`, `waitSecs` | Reddit posts matching keywords across Reddit or chosen subreddits: title, text, score, comment count, author, flair and links. Reads past the 240 posts one Reddit search shows. |
| `benthepythondev--reddit-comments-scraper` | `postUrls`, `maxCommentsPerPost`, `expandMoreComments`, `commentedAfter`, `onlyNew`, `monitorId`, `waitSecs` | Comments and nested replies from post links: text, author, score, time, depth and parent, one row per comment. |
| `benthepythondev--reddit-archive-scraper` | `subreddits`, `postIds`, `authors`, `authorHistory`, `searchQuery`, `commentQuery`, `sortOrder`, `minScore`, `afterDate`, `beforeDate`, `maxPosts`, `includeComments`, `maxCommentsPerPost`, `waitSecs` | Historical Reddit posts and comments by subreddit, user or post ID for a UTC date range, from public archives back to each subreddit's first archived post. |

### Social Media Data

Endpoint: `https://mcp.apify.com/?tools=benthepythondev/instagram-profile-scraper,benthepythondev/instagram-posts-scraper,benthepythondev/instagram-comments-scraper,benthepythondev/tiktok-profile-videos-scraper,benthepythondev/tiktok-comments-scraper,benthepythondev/youtube-transcript-scraper,benthepythondev/youtube-comments-scraper,benthepythondev/threads-user-posts-scraper`

| Tool | Inputs | Returns |
|---|---|---|
| `benthepythondev--instagram-profile-scraper` | `usernames`, `includeAbout`, `waitSecs` | One row per public Instagram username: follower count, following, bio, bio link destinations, verified and private flags, pronouns and Threads account. Missing accounts cost nothing. |
| `benthepythondev--instagram-posts-scraper` | `usernames`, `maxResults`, `postedAfter`, `postedBefore`, `waitSecs` | Posts of a public Instagram account, newest first: caption, date, likes, comment count, hashtags, mentions, tagged users, collaborators, location, images, carousel slides and video links. |
| `benthepythondev--instagram-comments-scraper` | `postUrls`, `maxResults`, `waitSecs` | Comments from Instagram posts and reels: text, author, time, likes, verified badge and post link. |
| `benthepythondev--tiktok-profile-videos-scraper` | `profiles`, `maxResults`, `postedAfter`, `waitSecs` | All videos of a TikTok user: views, likes, comments, shares, saves, engagement rate, caption, hashtags, sound, date and links. Photo posts included. |
| `benthepythondev--tiktok-comments-scraper` | `videoUrls`, `videoUrl`, `maxComments`, `includeReplies`, `maxRepliesPerComment`, `waitSecs` | Comments under TikTok videos and photo posts: text, author handle, likes, reply count, replies, language and TikTok flags (liked by creator, pinned, purchase intent). |
| `benthepythondev--youtube-transcript-scraper` | `videoUrls`, `preferredLanguages`, `includeAutoGenerated`, `outputFormat`, `includeVideoMetadata`, `translateTo`, `maxVideos`, `waitSecs` | YouTube captions as plain text, timestamped segments, SRT, VTT or JSON, with language, auto-generated flag, word count and video title. Reads existing caption tracks; does not transcribe audio. |
| `benthepythondev--youtube-comments-scraper` | `videoUrls`, `maxResults`, `sort`, `includeReplies`, `maxRepliesPerComment`, `waitSecs` | YouTube comments and reply threads from videos, Shorts and live streams: text, author, likes, pinned and hearted flags, top or newest order. |
| `benthepythondev--threads-user-posts-scraper` | `mode`, `usernames`, `maxResults`, `postedAfter`, `postedBefore`, `waitSecs` | Public Meta Threads posts back to the account's first: text, date, likes, replies, reposts, quotes, shares, mentions, links, image and video URLs, pinned and edited flags. Also reads replies and reposts tabs. |

### Local Business Leads

Endpoint: `https://mcp.apify.com/?tools=benthepythondev/google-maps-business-scraper,benthepythondev/google-maps-email-scraper,benthepythondev/website-contact-extractor,benthepythondev/tech-stack-detector`

| Tool | Inputs | Returns |
|---|---|---|
| `benthepythondev--google-maps-business-scraper` | `query`, `location`, `queries`, `locations`, `maxResults`, `geoSplit`, `startUrls`, `mode`, `minRating`, `minReviews`, `websiteFilter`, `skipClosedPlaces`, `requireWebsite`, `includeReviews`, `maxReviews`, `includePhotos`, `includeLeadScore`, `scrapeContacts`, `language`, `countryCode`, `onlyNew`, `monitorId`, `excludePlaceUrls`, `excludePlaceIds`, `debugMode`, `waitSecs` | Google Maps places for a niche and city: name, phone, website, address, rating and review count. Optional emails from each business website and optional lead score. |
| `benthepythondev--google-maps-email-scraper` | `query`, `location`, `queries`, `locations`, `maxResults`, `requireEmail`, `skipClosed`, `mode`, `placeUrls`, `websites`, `minRating`, `minReviews`, `language`, `countryCode`, `onlyNew`, `monitorId`, `excludePlaceIds`, `debugMode`, `waitSecs` | Google Maps places with published emails, phone numbers and social profiles: one row per business with primary email, every email with source, address, rating and place id. |
| `benthepythondev--website-contact-extractor` | `startUrls`, `maxResults`, `requireEmail`, `extractPhones`, `extractSocials`, `waitSecs` | Contact details a website publishes: emails with the page they appeared on, international phone numbers, social profiles and site name. Reads home, contact, imprint and about pages. |
| `benthepythondev--tech-stack-detector` | `urls`, `maxUrls`, `includeDns`, `waitSecs` | A website's email provider (Google Workspace, Microsoft 365, Zoho) and DNS-verified SaaS tools from MX, SPF and TXT records, plus CMS, frameworks, analytics, payments and CDN. |

### Real Estate Data

Endpoint: `https://mcp.apify.com/?tools=benthepythondev/zillow-scraper,benthepythondev/zillow-detail-scraper,benthepythondev/zillow-rentals-scraper,benthepythondev/zumper-rental-scraper,benthepythondev/craigslist-real-estate-scraper`

| Tool | Inputs | Returns |
|---|---|---|
| `benthepythondev--zillow-scraper` | `locations`, `properties`, `listingType`, `maxResults`, `minPrice`, `maxPrice`, `minBeds`, `minBaths`, `homeTypes`, `daysOnZillow`, `includeDetails`, `waitSecs` | Zillow homes for sale and recently sold homes by city, ZIP or search URL: price, beds, baths, living area, address, coordinates and listing URL. Optional agent phone, price history and schools. |
| `benthepythondev--zillow-detail-scraper` | `homes`, `maxComparables`, `includeZestimateHistory`, `includeLocationScores`, `waitSecs` | Property details for any US home by link, ZPID or street address: price, Zestimate, rent Zestimate, price and tax history, agent name and phone, schools, facts, climate risk and photos. |
| `benthepythondev--zillow-rentals-scraper` | `locations`, `maxResults`, `minRent`, `maxRent`, `minBeds`, `minBaths`, `propertyType`, `includeDetails`, `onlyChanges`, `monitorId`, `waitSecs` | Apartment and house rentals for a US city or ZIP: floor plans, available units, leasing phone, move-in specials, pet policy, rent and beds. `onlyChanges` returns new listings and rent cuts. |
| `benthepythondev--zumper-rental-scraper` | `mode`, `locations`, `location`, `propertyType`, `minPrice`, `maxPrice`, `minBeds`, `maxBeds`, `airbnbFriendly`, `listingUrls`, `maxListings`, `maxPages`, `includePhotos`, `useApifyProxy`, `onlyChanges`, `onlyPriceDrops`, `monitorId`, `firstRunMode`, `resetState`, `waitSecs` | Zumper rentals and rent cuts: rent range, beds, baths, address, ZIP, leasing phone, URL and 0 to 100 lead score. Unchanged monitor rows cost $0. |
| `benthepythondev--craigslist-real-estate-scraper` | `mode`, `city`, `category`, `listingType`, `minPrice`, `maxPrice`, `minBedrooms`, `searchQuery`, `postalCode`, `searchDistance`, `listingUrls`, `maxListings`, `includePhotos`, `includeContactInfo`, `includeLeadScore`, `onlyNew`, `trackPriceDrops`, `monitorId`, `seedOnly`, `waitSecs` | Craigslist FSBO homes and rentals: price, beds, baths, size, coordinates, photos, posting text, poster phones and emails, neighborhood price versus median, scam flag, by-owner flag and lead score. |

### Jobs Data

Endpoint: `https://mcp.apify.com/?tools=benthepythondev/remote-jobs-aggregator,benthepythondev/linkedin-jobs-scraper,benthepythondev/ats-jobs-aggregator,benthepythondev/upwork-jobs-scraper`

| Tool | Inputs | Returns |
|---|---|---|
| `benthepythondev--remote-jobs-aggregator` | `searchQueries`, `searchKeywords`, `platforms`, `maxJobsPerPlatform`, `maxTotalJobs`, `excludeKeywords`, `companyKeywords`, `locationKeywords`, `eligibleFrom`, `usOnly`, `minSalaryUsd`, `includeUnclearEligibility`, `excludeHybrid`, `visaSponsorshipOnly`, `jobTypes`, `seniorityLevels`, `salaryOnly`, `postedWithinDays`, `onlyNew`, `monitorId`, `firstRunMode`, `resetState`, `debugMode`, `waitSecs` | Jobs from seven remote boards, each tagged worldwide, region-restricted or hybrid with the employer's sentence as proof. `eligibleFrom` filters to a country; duplicates removed; `onlyNew` for monitoring. |
| `benthepythondev--linkedin-jobs-scraper` | `keywords`, `location`, `jobUrls`, `maxResults`, `maxPages`, `timeRange`, `sortBy`, `strictKeywords`, `workTypes`, `jobTypes`, `experienceLevels`, `onlyNew`, `monitorId`, `firstRunMode`, `resetState`, `proxyConfiguration`, `waitSecs` | Public LinkedIn job postings: full description, company, location, posting date, salary where shown, seniority, employment type, job function, industries and apply link. Search or paste job URLs. |
| `benthepythondev--ats-jobs-aggregator` | `sources`, `greenhouseCompanies`, `leverCompanies`, `ashbyCompanies`, `smartrecruitersCompanies`, `recruiteeCompanies`, `keywords`, `location`, `remoteOnly`, `includeDescription`, `maxResults`, `waitSecs` | Live postings from company career pages on Greenhouse, Lever, Ashby, SmartRecruiters and Recruitee: title, company, department, location, employment type, remote flag, posting date and job link. |
| `benthepythondev--upwork-jobs-scraper` | `queries`, `maxJobsPerQuery`, `postedWithinHours`, `jobType`, `experienceLevels`, `clientCountries`, `sortBy`, `includeClientDetails`, `waitSecs` | Upwork jobs for keywords or search URLs: title, full description, hourly rate or fixed budget, skills, experience level, proposals, posting time, and client country, total spent, hires, rating and payment verification. |

### Kleinanzeigen Germany Marketplace Listings

Endpoint: `https://mcp.apify.com/?tools=benthepythondev/kleinanzeigen-scraper`

| Tool | Inputs | Returns |
|---|---|---|
| `benthepythondev--kleinanzeigen-scraper` | `keywords`, `startUrls`, `category`, `locationCode`, `radiusKm`, `minPrice`, `maxPrice`, `onlyPriceNegotiable`, `fetchDetails`, `maxResults`, `delaySeconds`, `proxyConfiguration`, `waitSecs` | Kleinanzeigen.de listings by keyword, PLZ radius, category or price: title, EUR price, VB or fixed, PLZ, city, date, image and URL, plus price versus median and a possible scam flag. |

### Snapchat Stories & Highlights

Endpoint: `https://mcp.apify.com/?tools=benthepythondev/snapchat-stories-scraper`

| Tool | Inputs | Returns |
|---|---|---|
| `benthepythondev--snapchat-stories-scraper` | `usernames`, `includeActiveStory`, `includeCuratedHighlights`, `maxProfiles`, `maxSnapsPerProfile`, `waitSecs` | Active public stories and saved highlights: one row per snap with direct media link, preview image, type, title, publish time and location, plus creator username and name. |

### Instagram Audience Quality

Endpoint: `https://mcp.apify.com/?tools=benthepythondev/instagram-audience-quality-score`

| Tool | Inputs | Returns |
|---|---|---|
| `benthepythondev--instagram-audience-quality-score` | `usernames`, `sampleSize`, `includeSample`, `sessionCookie`, `waitSecs` | Audits a public Instagram account: samples the audience, looks up each profile and returns the share of likely fake or bot accounts, a 0 to 100 score, an A to F grade, reasons and the sampled accounts. |

### Facebook Profiles & Pages

Endpoint: `https://mcp.apify.com/?tools=benthepythondev/facebook-profile-scraper`

| Tool | Inputs | Returns |
|---|---|---|
| `benthepythondev--facebook-profile-scraper` | `profiles`, `maxItems`, `waitSecs` | Public Facebook profiles and Pages without login: name, profileId, pageId, username, verified badge, category, bio, exact followers, work, education, city, external links, published email, phone, address, cover photo and latest post date. |

### LinkedIn Posts & Comments

Endpoint: `https://mcp.apify.com/?tools=benthepythondev/linkedin-posts-scraper`

| Tool | Inputs | Returns |
|---|---|---|
| `benthepythondev--linkedin-posts-scraper` | `urls`, `maxPostsPerSource`, `maxPosts`, `waitSecs` | LinkedIn posts from post links, profiles or company pages: full text, date, author with followers, reactions, comment total, visible comments with authors, images, video, links and hashtags. |

### Yelp Business & Reviews

Endpoint: `https://mcp.apify.com/?tools=benthepythondev/yelp-intelligence-scraper`

| Tool | Inputs | Returns |
|---|---|---|
| `benthepythondev--yelp-intelligence-scraper` | `mode`, `searchQuery`, `location`, `businessUrls`, `maxBusinesses`, `maxReviewsPerBusiness`, `minRating`, `maxRating`, `includeSentiment`, `includeLeadScore`, `proxyConfiguration`, `waitSecs` | Yelp business names, ratings, exact review counts, addresses, phones, websites and up to 100 unique reviews per business. Optional rule-based sentiment and lead scores. |

### Redfin Rental Scraper: Rent Change Monitor & Value Score

Endpoint: `https://mcp.apify.com/?tools=benthepythondev/redfin-rental-scraper`

| Tool | Inputs | Returns |
|---|---|---|
| `benthepythondev--redfin-rental-scraper` | `mode`, `location`, `propertyType`, `minPrice`, `maxPrice`, `minBeds`, `maxBeds`, `minBaths`, `petsAllowed`, `listingUrls`, `maxListings`, `includePhotos`, `includeAmenities`, `onlyChanges`, `monitorId`, `firstRunMode`, `resetState`, `waitSecs` | Redfin rentals by city, ZIP or search link: rent, beds, baths, sqft, address, phone, amenities, photos and a 0-100 value score. `onlyChanges` returns new listings and rent changes with the previous rent. Limits: `maxListings` 1-500 (default 100), `listingUrls` up to 50, monitor state 5,000 listings for 90 days, up to 350 rentals per Redfin response. From $4 per 1,000 results; no Redfin login. |

### Zumper Rental Scraper & Rent Change Monitor

Endpoint: `https://mcp.apify.com/?tools=benthepythondev/zumper-rental-scraper`

| Tool | Inputs | Returns |
|---|---|---|
| `benthepythondev--zumper-rental-scraper` | `mode`, `locations`, `location`, `propertyType`, `minPrice`, `maxPrice`, `minBeds`, `maxBeds`, `airbnbFriendly`, `listingUrls`, `maxListings`, `maxPages`, `includePhotos`, `useApifyProxy`, `onlyChanges`, `onlyPriceDrops`, `monitorId`, `firstRunMode`, `resetState`, `waitSecs` | Zumper rentals and rent cuts: rent range, beds, baths, address, ZIP, leasing phone, URL and 0 to 100 lead score. Unchanged monitor rows cost $0. |

### Casa.it Italy Real Estate Listings

Endpoint: `https://mcp.apify.com/?tools=benthepythondev/casa-it-scraper`

| Tool | Inputs | Returns |
|---|---|---|
| `benthepythondev--casa-it-scraper` | `locations`, `channel`, `searchUrls`, `startUrls`, `includeDetails`, `maxResults`, `waitSecs` | Casa.it sale and rental listings: price, surface, rooms, bathrooms, floor, full address, coordinates, energy class, photos and the agency's name, phone number and office address. |

### Similarweb Traffic & GenAI Monitor

Endpoint: `https://mcp.apify.com/?tools=benthepythondev/similarweb-traffic-monitor`

| Tool | Inputs | Returns |
|---|---|---|
| `benthepythondev--similarweb-traffic-monitor` | `domains`, `maxResults`, `onlyChanges`, `firstRunMode`, `visitsChangeThresholdPct`, `genAiReferralOnly`, `stateKey`, `waitSecs` | Bulk Similarweb traffic per domain: monthly visits, rank, engagement, traffic sources including GenAI share, top countries and keywords. `onlyChanges` keeps a baseline and returns visits, GenAI, rank and keyword moves. |

### Tech Stack Detector

Endpoint: `https://mcp.apify.com/?tools=benthepythondev/tech-stack-detector`

| Tool | Inputs | Returns |
|---|---|---|
| `benthepythondev--tech-stack-detector` | `urls`, `maxUrls`, `includeDns`, `waitSecs` | A website's email provider (Google Workspace, Microsoft 365, Zoho) and DNS-verified SaaS tools from MX, SPF and TXT records, plus CMS, frameworks, analytics, payments and CDN. |

## Hosted MCPize servers

Fifteen additional servers run behind MCPize with their own endpoints, tool sets and pricing (free tier 25 to 100 calls per month, paid plans for higher volume, and keyless x402 at $0.01 USDC on Base for SocialBlade Creator Stats, Ad Library Intelligence, Business Data and Reddit Buying-Intent). SocialBlade Creator Stats has 18 read-only tools, hard capped at 10 profiles per call in get_creator_stats, with Free 50 calls/month, Pro $9/1,111 calls, Business $29/3,580 calls or $0.01 USDC per call via x402; YouTube, TikTok and Twitch include about 15 days of daily history, Instagram returns current numbers without daily history (SocialBlade login required), and spike flags are not fake-follower scores. Cars Data Intelligence has 3 read-only tools for Cars.com, IAAI salvage and AutoScout24 listings, hard capped at 20 vehicles per call, with Free 50 calls/month, Pro $9/916 calls and Business $29/2,954 calls. Shopping Prices & Listings has 12 read-only tools for Amazon, Walmart, TikTok Shop, Vinted, Marktplaats, TrustMate, Adobe Stock, Wix, Webflow, Pokemon and Yu-Gi-Oh data, hard capped at 10 to 30 rows per call, with Free 50 calls/month, Pro $9/1,111 calls and Business $29/3,580 calls. Instagram Video & Reels Downloader MCP has 20 read-only tools for Instagram post, reel and carousel details by URL, MP4 links, posts and comments plus 16 web and data tools (favicons, schema markup, charity jobs, Amazon search, Flippa and BizQuest listings, TikTok Creative Center, webpage text, site status, FSBO, NHTSA recalls, URL expansion, YouTube, Lemmy, Threads replies), hard capped at 1 to 20 rows or targets per call, with Free 50 calls/month, Pro $9/548 calls and Business $29/1,768 calls. More Tools 6 has 12 read-only tools for Meta ad video shot lists, GitHub and Hacker News buying-intent radars, Instagram audience overlap, branded client report PDFs, US building permits, Facebook Pages and posts with public contacts, Similarweb traffic, BizBuySell businesses for sale, OfferUp listings, Semrush domain overviews and Uber Eats restaurants and menus, hard capped at 1 to 20 rows per call, with Free 50 calls/month, Pro $9/230 calls and Business $29/743 calls. Reddit Buying-Intent & Competitor-Burn Lead Radar has 2 read-only tools (`find_buying_intent_leads`, `find_competitor_complaints`), hard capped at 10 subreddits and 20 returned rows per call, with Free 25 calls/month, Pro $9/250 calls, Business $29/1,000 calls or $0.01 USDC per call via x402. See the root [README](../README.md#hosted-servers) for endpoints and links. The SocialBlade, Ad Library Intelligence, Business Data, Cars Data Intelligence, Shopping Prices & Listings, Instagram Video & Reels Downloader MCP, More Tools 6, Reddit Buying-Intent, Listingrail, Feedguard, Listingrail Feeds, Reddit Posts Search Comments and Reddit Archive History folders also carry their own README pages.

## Authentication, billing and limits

- Sign-in: OAuth on the first connection, or `Authorization: Bearer <apify-token>` for clients without OAuth. Runs are billed to the user's own Apify account.
- Pricing: each Actor charges per result or per run at the price on its Apify Store page. The Apify free plan includes $5 of monthly prepaid usage. No Actor here needs a login, cookies or API key for the site it reads.
- Rate limit: the Apify MCP server allows up to 20 requests per second per user across all operations.
- Output size: a dataset page over 262144 bytes is returned as a download link rather than inline rows. Use `limit`, `offset` and `fields` to keep pages small.
- Account creation: [apify.com](https://apify.com/?fpr=qolupv) (affiliate link; commission at no extra cost).

## FAQ

### What is apify-web-data-mcp?
A documentation repository for remote MCP tool sets that run Apify Actors. Each tool set is a single `https://mcp.apify.com/?tools=...` URL that exposes selected scrapers as MCP tools to coding agents.

### What does one MCP tool call return?
The Actor tool call returns run metadata, dataset IDs, storage fields and output links. The rows come from `get-dataset-items` with the returned `datasetId` or `runId`.

### How much does it cost?
Each Actor bills per result or per run at the price on its Apify Store page, charged to the user's own Apify account. The Apify free plan includes $5 of monthly usage. There is no charge from this repository.

### Do I need an Apify account or API key?
Yes for Apify-hosted tool sets: sign in with OAuth on first connection or send an Apify API token as a Bearer header. The MCPize servers listed in the README have their own free tiers and keys.

### Which MCP clients work with it?
Any Streamable HTTP MCP client, including Claude Code, Claude Desktop, Cursor, VS Code, Codex and OpenCode. Use the JSON config shown above or the one-line `claude mcp add` command.

### Why does a tool call return RUNNING instead of rows?
The Actor run took longer than `waitSecs` (0 to 45 seconds). Use `get-actor-run` with the `runId` to wait, or call `get-dataset-items` with the `runId` after it finishes.

### Are these official Apify Actors?
They are community Actors published by `benthepythondev` on the Apify Store and run on Apify's hosted platform and MCP server. Apify's own docs are separate at [docs.apify.com/integrations/mcp](https://docs.apify.com/integrations/mcp).

## Source and links

- Repository: [github.com/benthepythondev00/apify-web-data-mcp](https://github.com/benthepythondev00/apify-web-data-mcp)
- Apify MCP server docs: [docs.apify.com/integrations/mcp](https://docs.apify.com/integrations/mcp)
- Config kit: [config-kit/README.md](../config-kit/README.md)
- Publisher: [apify.com/benthepythondev](https://apify.com/benthepythondev)
