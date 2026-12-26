# Web data tools for AI agents

[![benthepythondev00/apify-web-data-mcp MCP server](https://glama.ai/mcp/servers/benthepythondev00/apify-web-data-mcp/badges/score.svg)](https://glama.ai/mcp/servers/benthepythondev00/apify-web-data-mcp)

Tool sets for Claude, Cursor, VS Code and any other MCP client. Each one is an address of [Apify's hosted MCP server](https://docs.apify.com/integrations/mcp) that loads a fixed list of scrapers, so the agent gets a handful of tools for one job instead of the whole Apify Store. The exact tool names, input arguments and return fields for every set are in [docs/mcp-reference.md](docs/mcp-reference.md). Browse the repository listing, quality score, and tools online on [Glama](https://glama.ai/mcp/servers/benthepythondev00/apify-web-data-mcp) or test endpoints in [MCP Inspector](https://glama.ai/mcp/inspector).

## Connect

Add one of the addresses below as a remote MCP server (Streamable HTTP):

```json
{"mcpServers": {"reddit-data": {"url": "https://mcp.apify.com/?tools=benthepythondev/reddit-scraper,benthepythondev/reddit-search-scraper,benthepythondev/reddit-comments-scraper,benthepythondev/reddit-archive-scraper"}}}
```

The first connection opens Apify's sign-in page. A client without OAuth sends an Apify API token instead, as the header `Authorization: Bearer <token>`.

### Copy-paste configs

[mcp.json](config-kit/mcp.json) is a ready manifest for the five scrapers whose Store pages document MCP setup: Reddit, tech stack, Best Buy, Craigslist real estate and remote jobs. The [kit](config-kit/README.md) lists each tool's price and the client paths for Claude Code, Claude Desktop, Grok Build (formerly Cursor) and VS Code.

## What it costs

The tools run on your own Apify account. Each scraper charges per result, and its page in the Apify Store lists the price per plan. The Social Media Data tools below show their live Free-plan per-result price and Gold+ discount, and every call also charges a $0.00005 run start. Apify's free plan includes $5 of usage a month, and no scraper here needs a login or cookies for the site it reads.

New to Apify? [Create an account](https://apify.com/?fpr=qolupv). I may earn a commission at no extra cost to you.

## The tool sets

### UniProt Proteins Scraper - Protein Metadata

Search UniProtKB proteins: accession, gene names, organism, length, weight, keywords and links.

```
https://mcp.apify.com/?tools=benthepythondev/uniprot-proteins-scraper
```

- [UniProt Proteins Scraper - Protein Metadata](https://apify.com/benthepythondev/uniprot-proteins-scraper)

### Reddit Data

Reddit posts, comments, keyword search and historical archives as tools.

```
https://mcp.apify.com/?tools=benthepythondev/reddit-scraper,benthepythondev/reddit-search-scraper,benthepythondev/reddit-comments-scraper,benthepythondev/reddit-archive-scraper
```

- [Reddit Scraper: Posts & Full Comment Threads, Excel Rows, MCP](https://apify.com/benthepythondev/reddit-scraper)
- [Reddit Search Scraper - Keyword Posts, Date Range, No Login](https://apify.com/benthepythondev/reddit-search-scraper)
- [Reddit Comments Scraper - Threads & Replies to CSV, No Login](https://apify.com/benthepythondev/reddit-comments-scraper)
- [Reddit Archive Scraper — Historical Posts and Comments by Date](https://apify.com/benthepythondev/reddit-archive-scraper)

### Public Holidays Scraper: Any Country & Year

Public holidays for any country and year: dates, local and English names, type and regions as JSON.

```
https://mcp.apify.com/?tools=benthepythondev/public-holidays-scraper
```

- [Public Holidays Scraper - Any Country & Year](https://apify.com/benthepythondev/public-holidays-scraper)

### Social Media Data

Instagram, TikTok, YouTube and Threads profiles, posts, comments and transcripts. Live Apify Store prices per saved result (Free plan, Gold+ in brackets); every call charges a $0.00005 run start.

```
https://mcp.apify.com/?tools=benthepythondev/instagram-profile-scraper,benthepythondev/instagram-posts-scraper,benthepythondev/instagram-comments-scraper,benthepythondev/tiktok-profile-videos-scraper,benthepythondev/tiktok-comments-scraper,benthepythondev/youtube-transcript-scraper,benthepythondev/youtube-comments-scraper,benthepythondev/threads-user-posts-scraper
```

- [Instagram Profile Scraper - Bio Links, Follower Count, No Login](https://apify.com/benthepythondev/instagram-profile-scraper) — $0.002 per profile ($0.0017 Gold+)
- [Instagram Posts Scraper - Captions, Likes, Media, No Login](https://apify.com/benthepythondev/instagram-posts-scraper) — $0.0015 per post ($0.0012 Gold+)
- [Instagram Comments Scraper - Posts & Reels, No Login](https://apify.com/benthepythondev/instagram-comments-scraper) — $0.001 per comment ($0.00085 Gold+)
- [TikTok Profile & User Videos Scraper - All Videos, No Login](https://apify.com/benthepythondev/tiktok-profile-videos-scraper) — $0.0015 per video ($0.001275 Gold+)
- [TikTok Comments Scraper - Replies, Likes, No Login](https://apify.com/benthepythondev/tiktok-comments-scraper) — $0.00025 per result ($0.0002 Gold+)
- [YouTube Transcript Scraper - Text, SRT & VTT](https://apify.com/benthepythondev/youtube-transcript-scraper) — $0.003 per result ($0.0024 Gold+)
- [YouTube Comments Scraper — Replies, Shorts & Live](https://apify.com/benthepythondev/youtube-comments-scraper) — $0.001 per comment ($0.00085 Gold+)
- [Threads User Posts Scraper - Full Post History](https://apify.com/benthepythondev/threads-user-posts-scraper) — $0.003 per post ($0.00255 Gold+)

### Local Business Leads

Google Maps places with emails, phones and the tech stack of their websites.

```
https://mcp.apify.com/?tools=benthepythondev/google-maps-business-scraper,benthepythondev/google-maps-email-scraper,benthepythondev/website-contact-extractor,benthepythondev/tech-stack-detector
```

- [Google Maps Scraper - Business Leads by City: Phone & Website](https://apify.com/benthepythondev/google-maps-business-scraper)
- [Google Maps Email Extractor - Emails, Phones & Social Links](https://apify.com/benthepythondev/google-maps-email-scraper)
- [Website Contact & Email Extractor - Emails, Phones, Socials](https://apify.com/benthepythondev/website-contact-extractor)
- [Tech Stack Detector - Wappalyzer & BuiltWith Alternative](https://apify.com/benthepythondev/tech-stack-detector)

### Real Estate Data

Zillow homes and rentals, Zumper rentals and Craigslist housing listings as tools.

```
https://mcp.apify.com/?tools=benthepythondev/zillow-scraper,benthepythondev/zillow-detail-scraper,benthepythondev/zillow-rentals-scraper,benthepythondev/zumper-rental-scraper,benthepythondev/craigslist-real-estate-scraper
```

Exact MCP tool names, output fields and Apify Store prices per 1,000 dataset rows (Free plan, Gold+ in brackets). Every call also charges an Apify run-start event per GB of memory, at least one: $0.00005 on the Free plan for Zillow Search, Zillow Rentals, Zumper and Craigslist, and $0.005 for Zillow Detail.

- `benthepythondev--zillow-scraper` ([Zillow Search Scraper - Homes For Sale & Sold by City or ZIP](https://apify.com/benthepythondev/zillow-scraper)): $2 per 1,000 search rows on Free ($1.70 Gold+); `includeDetails` adds $3 per 1,000 ($2.55 Gold+), $5 per 1,000 with property details ($4.25 Gold+).
  Output fields: `input`, `errorCode`, `error`, `zpid`, `listingType`, `name`, `url`, `homeStatus`, `statusText`, `price`, `address`, `street`, `city`, `state`, `zip`, `latitude`, `longitude`, `bedrooms`, `bathrooms`, `livingArea`, `lotSize`, `homeType`, `daysOnZillow`, `soldDate`, `zestimate`, `rentZestimate`, `taxAssessedValue`, `brokerName`, `listingTags`, `openHouse`, `listingNote`, `unitCount`, `imageUrl`, `has3DTour`, `neighborhood`, `subdivision`, `county`, `countyFips`, `parcelId`, `pricePerSqft`, `lastSoldPrice`, `lastSoldDate`, `monthlyHoaFee`, `taxAnnualAmount`, `yearBuilt`, `stories`, `pageViews`, `favorites`, `agentName`, `agentPhone`, `agentEmail`, `agentLicense`, `coAgentName`, `coAgentPhone`, `brokerPhone`, `buyerAgentName`, `buyerBrokerName`, `mlsId`, `mlsName`, `listingUpdated`, `description`, `highlights`, `priceHistory`, `taxHistory`, `schools`, `facts`, `climateRisk`, `openHouses`, `nearbyHomes`, `photos`, `photoCount`, `virtualTourUrl`, `floorPlanUrl`, `detailsLevel`, `scrapedAt`.
- `benthepythondev--zillow-detail-scraper` ([Zillow Detail Scraper: Property Details by URL, ZPID, Address](https://apify.com/benthepythondev/zillow-detail-scraper)): $6 per 1,000 homes on Free ($5.10 Gold+), raised from $5 on 2026-12-17.
  Output fields: `input`, `zpid`, `url`, `homeStatus`, `mlsStatus`, `contingentListingType`, `isUnderContract`, `homeType`, `listingTags`, `address`, `street`, `city`, `state`, `zip`, `neighborhood`, `subdivision`, `county`, `countyFips`, `parcelId`, `latitude`, `longitude`, `price`, `zestimate`, `rentZestimate`, `pricePerSqft`, `lastSoldPrice`, `lastSoldDate`, `monthlyHoaFee`, `taxAssessedValue`, `taxAnnualAmount`, `bedrooms`, `bathrooms`, `livingArea`, `lotSize`, `yearBuilt`, `stories`, `daysOnZillow`, `pageViews`, `favorites`, `agentName`, `agentPhone`, `agentEmail`, `agentLicense`, `coAgentName`, `coAgentPhone`, `brokerName`, `brokerPhone`, `buyerAgentName`, `buyerBrokerName`, `mlsId`, `mlsName`, `listingUpdated`, `description`, `highlights`, `priceHistory`, `taxHistory`, `schools`, `facts`, `climateRisk`, `openHouses`, `nearbyHomes`, `photos`, `photoCount`, `virtualTourUrl`, `floorPlanUrl`, `detailsLevel`, `scrapedAt`, `walkScore`, `walkScoreDescription`, `transitScore`, `transitScoreDescription`, `bikeScore`, `bikeScoreDescription`, `zestimateHistory`, `comparables`, `grossRentalYield`, `priceToRentRatio`, `yieldBasis`, `staleListing`, `priceCuts`, `priceCutPercent`, `lastPriceCutDate`.
- `benthepythondev--zillow-rentals-scraper` ([Zillow Scraper: Apartments for Rent + Rent Change Monitor](https://apify.com/benthepythondev/zillow-rentals-scraper)): $5 per 1,000 listings on Free ($4.25 Gold+).
  Output fields: `listingId`, `listingType`, `name`, `url`, `address`, `street`, `city`, `state`, `zip`, `neighborhood`, `county`, `latitude`, `longitude`, `propertyType`, `rentMin`, `rentMax`, `baseRentMin`, `baseRentMax`, `bedsMin`, `bedsMax`, `baths`, `sqft`, `unitsAvailable`, `totalUnits`, `unitTypes`, `floorPlans`, `availableFrom`, `phone`, `leasingContact`, `agentName`, `brokerName`, `moveInSpecials`, `petPolicy`, `allowedPets`, `amenities`, `fees`, `leaseTerm`, `description`, `yearBuilt`, `daysOnZillow`, `rentZestimate`, `priceHistory`, `walkScore`, `transitScore`, `bikeScore`, `photoCount`, `imageUrl`, `has3DTour`, `detailsLoaded`, `scrapedAt`, `changeType`, `previousRent`, `currentRent`, `rentDelta`, `rentDeltaPct`, `previousUnitsAvailable`, `firstSeen`, `lastSeen`, `status`.
- `benthepythondev--zumper-rental-scraper` ([Zumper Scraper: Apartments for Rent + Rent Change Monitor](https://apify.com/benthepythondev/zumper-rental-scraper)): $15 per 1,000 listings on Free ($12 Gold+); rows with a contact phone add $10 per 1,000 ($8 Gold+).
  Output fields: `source`, `scraped_at`, `listing_id`, `url`, `name`, `address`, `street`, `city`, `state`, `zipcode`, `neighborhood`, `latitude`, `longitude`, `price_min`, `price_max`, `beds_min`, `beds_max`, `baths_min`, `baths_max`, `rating`, `property_type`, `amenities`, `pets_allowed`, `phone`, `agent_name`, `brokerage_name`, `feed_name`, `date_available`, `has_fees`, `image_ids`, `image_count`, `lead_score`, `change_type`, `monitor_id`, `first_seen_at`, `detected_at`, `days_since_last_change`, `previous_price_min`, `previous_price_max`, `price_change_amount`, `price_change_percent`.
- `benthepythondev--craigslist-real-estate-scraper` ([Craigslist Real Estate Scraper - FSBO Listings & Rentals](https://apify.com/benthepythondev/craigslist-real-estate-scraper)): $10 per 1,000 listings on Free ($7 Gold+).
  Output fields: `url`, `source`, `scraped_at`, `post_id`, `title`, `price`, `body`, `bedrooms`, `bathrooms`, `sqft`, `location`, `neighborhood`, `latitude`, `longitude`, `posting_date`, `photos`, `attributes`, `reply_link`, `by_owner`, `housing_type`, `isDeleted`, `contact_available`, `phone_numbers`, `emails`, `contactObfuscated`, `lead_score`, `medianGroup`, `medianGroupPrice`, `medianSampleSize`, `priceVsMedianPct`, `possibleScam`, `changeType`, `previousPrice`, `priceDropAmount`, `priceDropPct`, `monitorId`, `firstSeenAt`, `removedReason`.

The same listings without Apify: [Listingrail](https://listingrail.com/mcp/) is a remote real estate listings MCP server at `https://listingrail.com/mcp` covering 22 portals (24 sources) in 13 countries (Zillow, Realtor.com, Redfin, Rightmove, Zoopla, Idealista, ImmoScout24, Funda, Leboncoin, Daft.ie, Bayut and more) in one JSON schema. Send the key as `Authorization: Bearer re_...` (`list_sources` is free; `search_listings` and `get_listing` cost 1 credit per returned listing, 0 credits on empty or failed reads). Tiers: Free 250 listings/month (no card), Pack $9 once (2,500), Lite $10/mo (2,500), Starter $49/mo (25,000), Growth $149/mo (90,000), Feed $499/mo (250,000 + 25 daily monitors).

[![Listingrail MCP connector](https://glama.ai/mcp/connectors/io.github.benthepythondev00/listingrail/badges/score.svg)](https://glama.ai/mcp/connectors/io.github.benthepythondev00/listingrail)

### Jobs Data

Remote job boards, LinkedIn jobs, company ATS pages and Upwork jobs as tools.

```
https://mcp.apify.com/?tools=benthepythondev/remote-jobs-aggregator,benthepythondev/linkedin-jobs-scraper,benthepythondev/ats-jobs-aggregator,benthepythondev/upwork-jobs-scraper
```

- [Remote Jobs Scraper: Worldwide vs US-only Filter, 7 Boards](https://apify.com/benthepythondev/remote-jobs-aggregator)
- [LinkedIn Jobs Scraper - Full Descriptions, No Login](https://apify.com/benthepythondev/linkedin-jobs-scraper)
- [ATS Jobs Aggregator - Greenhouse, Lever, Ashby & More](https://apify.com/benthepythondev/ats-jobs-aggregator)
- [Upwork Jobs Scraper - Job Alerts & Client Details, No Login](https://apify.com/benthepythondev/upwork-jobs-scraper)

### Kleinanzeigen Germany Marketplace Listings

Kleinanzeigen.de classifieds with price, city, date and a price-versus-median flag. No login.

```
https://mcp.apify.com/?tools=benthepythondev/kleinanzeigen-scraper
```

- [🇩🇪 Kleinanzeigen Scraper - German Marketplace Data](https://apify.com/benthepythondev/kleinanzeigen-scraper)

### Snapchat Stories & Highlights

Public Snapchat stories and highlights as JSON: media URLs, previews, timestamps, creator profile.

```
https://mcp.apify.com/?tools=benthepythondev/snapchat-stories-scraper
```

- [Snapchat Stories Scraper - Active Stories and Highlights](https://apify.com/benthepythondev/snapchat-stories-scraper)

### Instagram Audience Quality

Audit a public Instagram account's audience: fake-follower share, score, A-F grade, reasons.

```
https://mcp.apify.com/?tools=benthepythondev/instagram-audience-quality-score
```

- [Instagram Fake Follower Check - Audience Quality Score](https://apify.com/benthepythondev/instagram-audience-quality-score)

### Facebook Profiles & Pages

Public Facebook profiles and Pages as JSON: bio, followers, work, links, email, phone.

```
https://mcp.apify.com/?tools=benthepythondev/facebook-profile-scraper
```

- [Facebook Profile Scraper - Public Profiles & Pages, No Login](https://apify.com/benthepythondev/facebook-profile-scraper)

### LinkedIn Posts & Comments

LinkedIn posts with their comments, reactions and author as JSON. No login.

```
https://mcp.apify.com/?tools=benthepythondev/linkedin-posts-scraper
```

- [LinkedIn Posts Scraper - No Login, With Comments](https://apify.com/benthepythondev/linkedin-posts-scraper)

### Yelp Business & Reviews

Yelp businesses, ratings, contacts and up to 100 reviews each as JSON. Pay per result.

```
https://mcp.apify.com/?tools=benthepythondev/yelp-intelligence-scraper
```

- [Yelp Business & Reviews Scraper](https://apify.com/benthepythondev/yelp-intelligence-scraper)

### Redfin Rental Scraper: Rent Change Monitor & Value Score

Redfin rentals by city or ZIP: 0-100 value score, rent changes, 1-500 listings/run, from $4/1k.

```
https://mcp.apify.com/?tools=benthepythondev/redfin-rental-scraper
```

- [Redfin Rental Scraper + Rent Change Monitor](https://apify.com/benthepythondev/redfin-rental-scraper)

Tested storefront schema and limits: rows carry rent, beds, baths, sqft, address, phone, amenities, photos and a 0-100 value score; `onlyChanges` returns new listings and rent changes with the previous rent. `maxListings` is 1-500 (default 100), `listingUrls` up to 50, the monitor keeps up to 5,000 listings for 90 days, and Redfin returns up to 350 rentals per response. From $4 per 1,000 results; no Redfin login.

### Zumper Rental Scraper & Rent Change Monitor

Zumper rentals by city or ZIP as JSON: rent, beds, baths, amenities, photos and rent changes.

```
https://mcp.apify.com/?tools=benthepythondev/zumper-rental-scraper
```

- [Zumper Scraper: Apartments for Rent + Rent Change Monitor](https://apify.com/benthepythondev/zumper-rental-scraper)

### PadMapper Rental Scraper & Rent Change Monitor

PadMapper rentals in US and Canada cities as JSON: rent, beds, baths, amenities, photos, changes.

```
https://mcp.apify.com/?tools=benthepythondev/padmapper-rental-scraper
```

- [PadMapper Rental Scraper + Rent Change Monitor](https://apify.com/benthepythondev/padmapper-rental-scraper)

### Casa.it Italy Real Estate Listings

Casa.it listings for sale or rent: price, rooms, surface, address, agency phone.

```
https://mcp.apify.com/?tools=benthepythondev/casa-it-scraper
```

- [Casa.it Scraper - Italy Real Estate](https://apify.com/benthepythondev/casa-it-scraper)

### Nationalize Name Scraper: Nationality by First Name

Name nationality probabilities: up to 5 country codes with probability and sample count.

```
https://mcp.apify.com/?tools=benthepythondev/nationalize-name-scraper
```

- [Nationalize Name Scraper](https://apify.com/benthepythondev/nationalize-name-scraper)

### Similarweb Traffic & GenAI Monitor

Bulk Similarweb traffic per domain: visits, rank, engagement, traffic sources with GenAI share, top countries and keywords, plus a change-only monitor mode.

```
https://mcp.apify.com/?tools=benthepythondev/similarweb-traffic-monitor
```

- [Similarweb Traffic & GenAI Monitor - Visits, Rank, Changes](https://apify.com/benthepythondev/similarweb-traffic-monitor)

### Tech Stack Detector

A website's CMS, frameworks, analytics, payments, CDN and DNS-verified email provider as JSON.

```
https://mcp.apify.com/?tools=benthepythondev/tech-stack-detector
```

- [Tech Stack Detector - Wappalyzer & BuiltWith Alternative](https://apify.com/benthepythondev/tech-stack-detector)

### NASA Space Intelligence: APOD & Asteroids

NASA APOD images and near-Earth asteroid data as JSON, ranked by a 0-100 discovery score.

```
https://mcp.apify.com/?tools=benthepythondev/nasa-space-intelligence
```

- [🛰️ NASA Space Intelligence - APOD & Asteroids Data](https://apify.com/benthepythondev/nasa-space-intelligence)

### EPA ECHO Facilities: Compliance & Inspections

US EPA ECHO facilities with compliance, inspections, penalties and locations as JSON.

```
https://mcp.apify.com/?tools=benthepythondev/epa-echo-facilities-scraper
```

- [EPA ECHO Facilities Scraper - Compliance and Inspection Data](https://apify.com/benthepythondev/epa-echo-facilities-scraper)

### YC Jobs: Y Combinator Startup Hiring Data

Y Combinator startup jobs as JSON: title, company, YC batch, salary, equity, visa and apply link.

```
https://mcp.apify.com/?tools=benthepythondev/yc-jobs-scraper
```

- [YC Jobs Scraper - Startup Hiring Data](https://apify.com/benthepythondev/yc-jobs-scraper)

### Immowelt: German Real Estate Listings & Prices

Immowelt.de German rental and sale listings as JSON: price, size, rooms, address, agent contact.

```
https://mcp.apify.com/?tools=benthepythondev/immowelt-scraper
```

- [Immowelt Scraper - German Real Estate Listings](https://apify.com/benthepythondev/immowelt-scraper)

### Gelbe Seiten Scraper: German Yellow Pages B2B Leads

German Gelbe Seiten business listings as JSON: name, address, phone, email, fax and website.

```
https://mcp.apify.com/?tools=benthepythondev/gelbe-seiten-scraper
```

- [📒 Gelbe Seiten Scraper - German B2B Leads](https://apify.com/benthepythondev/gelbe-seiten-scraper)

### Anime & Manga Scraper for AniList: Scores, Genres, Studios

Search AniList anime and manga by title, season or genre: scores, genres, studios, dates.

```
https://mcp.apify.com/?tools=benthepythondev/anilist-anime-scraper
```

- [Anime & Manga Scraper for AniList: Scores, Genres, Studios](https://apify.com/benthepythondev/anilist-anime-scraper)

### Federal Register Intelligence: US Rules & Notices

US federal rules, proposed rules, notices and comment deadlines as JSON from the official API.

```
https://mcp.apify.com/?tools=benthepythondev/federal-register-intelligence
```

- [🏛️ Federal Register Intelligence - Track US Rules](https://apify.com/benthepythondev/federal-register-intelligence)

### Reactome Pathways Scraper: Stable IDs, Species, Compartments

Search Reactome pathways: stable IDs, names, species, disease flags and compartments as JSON.

```
https://mcp.apify.com/?tools=benthepythondev/reactome-pathways-scraper
```

- [Reactome Pathways Scraper](https://apify.com/benthepythondev/reactome-pathways-scraper)

### Kalshi Markets Scraper: Live Prediction Market Data

Kalshi prediction markets as JSON: tickers, titles, status, open and close times.

```
https://mcp.apify.com/?tools=benthepythondev/kalshi-markets-scraper
```

- [Kalshi Markets Scraper - Prediction Market Data](https://apify.com/benthepythondev/kalshi-markets-scraper)

### Swiss Open Data Scraper: Federal Dataset Catalog

Search Swiss open datasets on opendata.swiss: titles, publishers, dates, licenses and resources.

```
https://mcp.apify.com/?tools=benthepythondev/swiss-open-data-scraper
```

- [Swiss Open Data Scraper - Federal Dataset Catalog](https://apify.com/benthepythondev/swiss-open-data-scraper)

### SF Open Data Scraper: San Francisco Dataset Catalog

Search San Francisco Open Data datasets: IDs, categories, update dates, download counts, links.

```
https://mcp.apify.com/?tools=benthepythondev/sf-open-data-scraper
```

- [SF Open Data Scraper](https://apify.com/benthepythondev/sf-open-data-scraper)

### Remotive Remote Jobs Intelligence: AI-Scored Job Listings

Remote jobs from Remotive with salary ranges, filters and an opportunity score (0-100).

```
https://mcp.apify.com/?tools=benthepythondev/remotive-jobs-intelligence
```

- [💼 Remotive Remote Jobs Intelligence - AI-Scored](https://apify.com/benthepythondev/remotive-jobs-intelligence)

### Google Maps Reviews Scraper: Ratings, Text & Dates

The 3-5 Google Maps reviews visible without login, per place: rating, text, date and owner reply.

```
https://mcp.apify.com/?tools=benthepythondev/google-maps-reviews-scraper
```

- [Google Maps Reviews Scraper - Ratings, Text & Dates](https://apify.com/benthepythondev/google-maps-reviews-scraper)

### Sunrise Sunset Times Scraper: Solar Schedule Data

Sunrise, sunset, solar noon, civil twilight, day length for any coordinate, from sunrise-sunset.org.

```
https://mcp.apify.com/?tools=benthepythondev/sunrise-sunset-times-scraper
```

- [Sunrise Sunset Times Scraper - Solar Schedule Data](https://apify.com/benthepythondev/sunrise-sunset-times-scraper)

### cdnjs Scraper: JavaScript & CSS CDN Library Metadata

Query cdnjs for JavaScript and CSS library versions, licenses, CDN URLs and GitHub repos.

```
https://mcp.apify.com/?tools=benthepythondev/cdnjs-libraries-scraper
```

- [cdnjs Scraper - JavaScript & CSS CDN Library Metadata](https://apify.com/benthepythondev/cdnjs-libraries-scraper)

### USGS Water Data Scraper: Live Site Readings

Live USGS NWIS readings by site and parameter: value, unit, time, qualifiers, station, coordinates.

```
https://mcp.apify.com/?tools=benthepythondev/usgs-water-data-scraper
```

- [USGS Water Data Scraper - Live Site Readings](https://apify.com/benthepythondev/usgs-water-data-scraper)

### Paleobiology Database Scraper: Fossil Occurrences

Search Paleobiology Database fossil occurrences: IDs, names, rank code, ages, country, coordinates.

```
https://mcp.apify.com/?tools=benthepythondev/paleobiology-database-scraper
```

- [Paleobiology Database Scraper - Fossil Data](https://apify.com/benthepythondev/paleobiology-database-scraper)

### 7Timer Weather Forecast API: Worldwide by Coordinates

7Timer forecast by coordinates: temperature, weather, cloud cover, rain, humidity and wind as JSON.

```
https://mcp.apify.com/?tools=benthepythondev/7timer-civil-scraper
```

- [7Timer Weather Forecast API: Worldwide by Coordinates](https://apify.com/benthepythondev/7timer-civil-scraper)

### DataCite DOI Scraper: Research Metadata Search

DataCite DOI records: title, creators, publisher, year, type, subjects, abstract, dates, DOI link.

```
https://mcp.apify.com/?tools=benthepythondev/datacite-doi-scraper
```

- [DataCite DOI Scraper - Research Metadata Search](https://apify.com/benthepythondev/datacite-doi-scraper)

### n8n Integrations Scraper: Automation App Directory

Public n8n.io integration cards as JSON: app name, item URL, summary and source page URLs.

```
https://mcp.apify.com/?tools=benthepythondev/n8n-integrations-scraper
```

- [n8n Integrations Scraper - Automation App Data](https://apify.com/benthepythondev/n8n-integrations-scraper)

### RubyGems Packages Scraper: Gem Search & Metadata

Search RubyGems gems by keyword: names, versions, downloads, authors, licenses and links as JSON.

```
https://mcp.apify.com/?tools=benthepythondev/rubygems-packages-scraper
```

- [RubyGems Packages Scraper - Ruby Package Metadata](https://apify.com/benthepythondev/rubygems-packages-scraper)

### D&D 5e Spells Scraper: Spell Index & API Links

Search D&D 5e spells by name: canonical indexes, names, API paths and source links as JSON.

```
https://mcp.apify.com/?tools=benthepythondev/dnd5e-spells-scraper
```

- [D&D 5e Spells Scraper - Rules Reference Data](https://apify.com/benthepythondev/dnd5e-spells-scraper)

### GBIF Species Scraper: Biodiversity Taxonomy Data

Search GBIF species by name: taxon key, scientific name, rank, status and kingdom to genus as JSON.

```
https://mcp.apify.com/?tools=benthepythondev/gbif-species-scraper
```

- [GBIF Species Scraper - Biodiversity Taxonomy Data](https://apify.com/benthepythondev/gbif-species-scraper)

### Dublin Open Data Scraper: Smart Dublin CKAN Datasets

Search Smart Dublin CKAN datasets: titles, publishers, tags, resource URLs and metadata as JSON.

```
https://mcp.apify.com/?tools=benthepythondev/dublin-open-data-scraper
```

- [Dublin Open Data Scraper](https://apify.com/benthepythondev/dublin-open-data-scraper)

### Pinterest Scraper: Boards, Profiles, Search & Pin Details

Pinterest pins as JSON: boards, profiles, search, pin links, image, video, saves, creator and board.

```
https://mcp.apify.com/?tools=benthepythondev/pinterest-board-scraper
```

- [Pinterest Scraper - Boards, Profiles, Search & Pin Details](https://apify.com/benthepythondev/pinterest-board-scraper)

### Chicago Open Data Catalog Scraper: Public Datasets

Search Chicago's public data catalog: dataset names, categories, tags, page views, dates and links.

```
https://mcp.apify.com/?tools=benthepythondev/chicago-open-data-catalog-scraper
```

- [Chicago Open Data Catalog Scraper - Public Datasets](https://apify.com/benthepythondev/chicago-open-data-catalog-scraper)

### OBIS Marine Occurrences Scraper: Species Records

OBIS marine species occurrences: taxonomy, coordinates, depth, dates, dataset and IDs.

```
https://mcp.apify.com/?tools=benthepythondev/obis-marine-occurrences-scraper
```

- [OBIS Marine Occurrences Scraper - Species Records](https://apify.com/benthepythondev/obis-marine-occurrences-scraper)

### Goodreads Reviews Scraper: Book Ratings and Text

Goodreads book reviews as JSON: star rating, full text, reviewer stats, shelves, tags.

```
https://mcp.apify.com/?tools=benthepythondev/goodreads-reviews-scraper
```

- [Goodreads Reviews Scraper - Book Ratings and Text](https://apify.com/benthepythondev/goodreads-reviews-scraper)

### CTA Transit Alerts Scraper: Chicago Bus & Train Alerts

CTA bus and train alerts as JSON: alert id, headline, impact, severity score, description, link.

```
https://mcp.apify.com/?tools=benthepythondev/cta-transit-alerts-scraper
```

- [CTA Transit Alerts Scraper](https://apify.com/benthepythondev/cta-transit-alerts-scraper)

### Blockstream Blocks Scraper: Bitcoin Block Data

Latest Bitcoin blocks from Blockstream: height, hash, tx count, size, weight and difficulty as JSON.

```
https://mcp.apify.com/?tools=benthepythondev/blockstream-blocks-scraper
```

- [Blockstream Blocks Scraper](https://apify.com/benthepythondev/blockstream-blocks-scraper)

### Reclame Aqui Scraper: Brazil Complaints & Company Reputation

Reclame Aqui complaints & company reputation as JSON: status, scores, CNPJ, replies.

```
https://mcp.apify.com/?tools=benthepythondev/reclame-aqui-complaints-scraper
```

- [Reclame Aqui Scraper - Complaints & Reputation, No Login](https://apify.com/benthepythondev/reclame-aqui-complaints-scraper)

### TrustMate Reviews Scraper: Company Reviews & Replies

TrustMate company reviews as JSON: grade, text, author, translation, verified and replies.

```
https://mcp.apify.com/?tools=benthepythondev/trustmate-reviews-scraper
```

- [TrustMate Reviews Scraper - Company Feedback](https://apify.com/benthepythondev/trustmate-reviews-scraper)

### Flathub Apps Scraper: Linux Flatpak App IDs

Flathub Linux app IDs as JSON: app_id, app_url, source and scraped_at, up to 1,000 rows per run.

```
https://mcp.apify.com/?tools=benthepythondev/flathub-apps-scraper-v2
```

- [Flathub Apps Scraper - Linux Application Catalog](https://apify.com/benthepythondev/flathub-apps-scraper-v2)

### YouTube Search Results Scraper: Keywords to CSV & JSON

Search YouTube by keyword, no API key: titles, links, views, channels, rank, filters as JSON.

```
https://mcp.apify.com/?tools=benthepythondev/youtube-search-results-scraper
```

- [YouTube Search Results Scraper - Keywords to CSV, No API Key](https://apify.com/benthepythondev/youtube-search-results-scraper)

### Pinpoint Jobs Scraper: Public RSS Vacancies

Public Pinpoint RSS jobs as JSON: title, department, location, compensation, description and URL.

```
https://mcp.apify.com/?tools=benthepythondev/pinpoint-jobs-scraper
```

- [Pinpoint Jobs Scraper - Public RSS Vacancies](https://apify.com/benthepythondev/pinpoint-jobs-scraper)

### Swiss Transport Scraper: Station Names, IDs & Coordinates

Search Swiss public-transport stations by name: station IDs, names, coordinates and mode icons.

```
https://mcp.apify.com/?tools=benthepythondev/swiss-transport-scraper
```

- [Swiss Transport Scraper - Stations and Locations](https://apify.com/benthepythondev/swiss-transport-scraper)

### Free Dictionary Scraper: Word Definitions, Phonetics & Audio

Look up English word definitions, phonetics, audio URLs, synonyms and origin as JSON.

```
https://mcp.apify.com/?tools=benthepythondev/free-dictionary-scraper
```

- [Free Dictionary Scraper](https://apify.com/benthepythondev/free-dictionary-scraper)

### arXiv Scraper: Scientific Papers, Abstracts & PDF Links

Search arXiv papers: titles, authors, abstracts, categories, DOI, dates and PDF links.

```
https://mcp.apify.com/?tools=benthepythondev/arxiv-scraper
```

- [🔬 arXiv Scraper - Scientific Papers, Abstracts & PDFs](https://apify.com/benthepythondev/arxiv-scraper)

### ImmoScout24 Scraper: German Real Estate Listings & Agent Contacts

ImmoScout24 Germany listings as JSON: price, area, rooms, address, GPS and optional agent phone.

```
https://mcp.apify.com/?tools=benthepythondev/immobilienscout24-scraper
```

- [ImmoScout24 Scraper - German Real Estate](https://apify.com/benthepythondev/immobilienscout24-scraper)

### UK Data.gov Datasets Scraper: Government Open Data Catalog

Search data.gov.uk datasets as JSON: titles, publishers, licenses, dates, tags, resources.

```
https://mcp.apify.com/?tools=benthepythondev/uk-data-gov-datasets-scraper
```

- [UK Data.gov Datasets Scraper - Open Data Catalog](https://apify.com/benthepythondev/uk-data-gov-datasets-scraper)

### FEC Candidates Scraper: US Election Records & Committees

Search FEC candidates by name: IDs, party, office, state, district, election years, committees.

```
https://mcp.apify.com/?tools=benthepythondev/fec-candidates-scraper
```

- [FEC Candidates Scraper - US Election Records](https://apify.com/benthepythondev/fec-candidates-scraper)

### Spamhaus DROP Scraper - High-Risk Network Ranges

Spamhaus DROP IPv4 ranges with SBL references for firewall blocklists and threat research.

```
https://mcp.apify.com/?tools=benthepythondev/spamhaus-drop-scraper
```

- [Spamhaus DROP Scraper - High-Risk Network Ranges](https://apify.com/benthepythondev/spamhaus-drop-scraper)

### Foundit Jobs Scraper: India Jobs, Companies & Skills

Foundit India jobs as JSON: title, company, location, salary, experience, skills and apply URL.

```
https://mcp.apify.com/?tools=benthepythondev/foundit-jobs-scraper
```

- [Foundit Jobs Scraper - India Hiring Data](https://apify.com/benthepythondev/foundit-jobs-scraper)

### PubMed Scraper: Biomedical Literature & Citations

Search PubMed citations: titles, authors, journal, dates, DOI, PMID, article types and links.

```
https://mcp.apify.com/?tools=benthepythondev/pubmed-scraper
```

- [PubMed Scraper: Biomedical Literature & Citations](https://apify.com/benthepythondev/pubmed-scraper)

### TikTok Search Scraper: Date Filter & Exact Match

Search TikTok posts by keyword in an exact UTC date window: views, likes, author, hashtags.

```
https://mcp.apify.com/?tools=benthepythondev/tiktok-search-date-filter-scraper
```

- [TikTok Search Scraper: Date Filter & Exact Match](https://apify.com/benthepythondev/tiktok-search-date-filter-scraper)

### Real Estate Agent Lead Scraper - Realtor Emails & Phones

Real estate agents and agencies by city: website emails, phones, addresses, ratings and lead scores.

```
https://mcp.apify.com/?tools=benthepythondev/real-estate-agent-lead-scraper
```

- [Real Estate Agent & Agency Lead Scraper - Realtor Emails](https://apify.com/benthepythondev/real-estate-agent-lead-scraper)
- Inputs: `query` (default "real estate agents"), `location` (default "Austin, TX"), `maxResults` (1 to 2,000, default 10), `requireEmail` (default false), `mode` (`search` or `websites`). Pay per result: $5 per 1,000 leads plus $5 per 1,000 leads with an email on Free ($8 per 1,000 with email on Gold).

### Blockchair Bitcoin Stats: Hashrate, Mempool & Fees

One live Bitcoin network row: hashrate, mempool, five-tier sat/vB fees, price, market cap.

```
https://mcp.apify.com/?tools=benthepythondev/blockchair-stats-scraper
```

- [Blockchair Bitcoin Stats - Hashrate, Mempool, Fees & Market Cap](https://apify.com/benthepythondev/blockchair-stats-scraper)

### Pracuj.pl Scraper: Poland Jobs, Salaries & Companies

Pracuj.pl jobs in Poland as JSON: salary, company, location, technologies, contracts and apply URLs.

```
https://mcp.apify.com/?tools=benthepythondev/pracuj-scraper
```

- [Pracuj.pl Scraper - Poland Jobs and Salaries](https://apify.com/benthepythondev/pracuj-scraper)

### Facebook Marketplace Scraper: Exact Location, No Login

Facebook Marketplace listings by keyword or location: title, price, city, date, sold flag, photo.

```
https://mcp.apify.com/?tools=benthepythondev/facebook-marketplace-scraper
```

- [Facebook Marketplace Scraper - Exact Location, No Login](https://apify.com/benthepythondev/facebook-marketplace-scraper)

### Naukri Jobs Scraper: India Job Postings & Hiring Data

Naukri India jobs as JSON: title, company, location, salary, experience, skills and job URL.

```
https://mcp.apify.com/?tools=benthepythondev/naukri-jobs-scraper
```

- [Naukri Jobs Scraper - India Job Postings](https://apify.com/benthepythondev/naukri-jobs-scraper)

### OpenAIRE Research Scraper: Publications & Datasets

Search OpenAIRE research outputs: titles, creators, dates, descriptions and access status.

```
https://mcp.apify.com/?tools=benthepythondev/openaire-research-scraper
```

- [OpenAIRE Research Scraper - Publications and Datasets](https://apify.com/benthepythondev/openaire-research-scraper)

### E-commerce Price Monitor: Amazon, eBay & Shopify

Amazon, eBay and Shopify product prices as JSON: title, price, currency, stock, brand.

```
https://mcp.apify.com/?tools=benthepythondev/ecommerce-price-monitor
```

- [💰 E-commerce Price Monitor - Amazon, eBay & Shopify](https://apify.com/benthepythondev/ecommerce-price-monitor)

### Instagram Scraper: Profiles, Posts, Reels & Comments

Instagram profiles, posts, reels and comments as JSON: captions, counts, no login.

```
https://mcp.apify.com/?tools=benthepythondev/instagram-intelligence-scraper
```

- [Instagram Scraper - Profiles, Posts & Reels](https://apify.com/benthepythondev/instagram-intelligence-scraper)

### iNaturalist Places Search Scraper: Place IDs & Bounding Boxes

Search iNaturalist places by name: place IDs, slugs, coordinates and bounding boxes as JSON.

```
https://mcp.apify.com/?tools=benthepythondev/inaturalist-places-search-scraper
```

- [Inaturalist Places Search Scraper](https://apify.com/benthepythondev/inaturalist-places-search-scraper)


### Idealista API: Spain, Italy & Portugal Property Listings

Idealista Spain, Italy and Portugal rent and sale listings as JSON: price, beds, photos, GPS.

```
https://mcp.apify.com/?tools=benthepythondev/idealista-api
```

- [Idealista API: Listings as JSON](https://apify.com/benthepythondev/idealista-api)

Live searches need a provider API key in the `apiKey` input (250 free listings a month). Without a key the Actor returns its bundled 10-listing Madrid rent sample snapshot. Spain, Italy and Portugal only; Italy and Portugal use the `milano, it` / `lisboa, pt` suffix.

### Docker Hub Library Scraper: Images & Pull Counts

Official Docker Hub library images as JSON: pulls, stars, media types, storage size and dates.

```
https://mcp.apify.com/?tools=benthepythondev/dockerhub-library-list2-scraper
```

- [Docker Hub Library Scraper - Images & Pull Counts](https://apify.com/benthepythondev/dockerhub-library-list2-scraper)

Official Docker Hub library images from the public hub.docker.com API with 16 fields: name, description, namespace, pull count, star count, media types, storage size and dates. No Docker Hub login or API key. `maxResults` is 1 to 1000 and Docker Hub caps one page at 100 rows, so a run returns at most 100 images. From $2.00 per 1,000 results on Gold ($2.50 on Free) plus a $0.00005 run start.

### Hex.pm Packages Scraper: Elixir Package Metadata & Downloads

Search Hex.pm Elixir packages: versions, downloads, licenses and links as JSON.

```
https://mcp.apify.com/?tools=benthepythondev/hex-pm-packages-list2-scraper
```

- [Hex Pm Packages List2 Scraper](https://apify.com/benthepythondev/hex-pm-packages-list2-scraper)

Keyword search over the public Hex.pm package API (`/api/packages?search=<query>&sort=downloads`), first 100 matches: 16 fields per package including name, description, latest and latest stable version, all-time and daily downloads, licenses, releases URL, docs URL and repository. No API key or login. From $2.00 per 1,000 results; `query` defaults to `phoenix` and `maxResults` to 3.

### CIRCL CVE Last API Scraper: Latest Vulnerability Records

Latest CIRCL CVE records as JSON: id, CVSS vector, aliases, versions, references and dates.

```
https://mcp.apify.com/?tools=benthepythondev/circl-cve-last-api-scraper
```

- [Circl Cve Last API Scraper](https://apify.com/benthepythondev/circl-cve-last-api-scraper)

Collects the public CIRCL CVE last API feed into 12 fields per row: id, url, type, references type, CVSS vector, aliases, details, modified, published, affected versions, source and scraped_at. No source login or API key. `maxResults` is 1 to 1000 and the feed serves the 30 most recent records, so a run returns at most 30 rows (default 3). From $2.00 per 1,000 results on Gold ($2.50 on Free) plus a $0.00005 run start.

### Website Screenshot Scraper: Full-Page, Element & PDF

Capture public URLs or raw HTML as PNG, JPEG, WebP or PDF with element, mobile and dark mode.

```
https://mcp.apify.com/?tools=benthepythondev/website-screenshot-scraper
```

- [Website Screenshot Scraper: Full-Page, Element & PDF](https://apify.com/benthepythondev/website-screenshot-scraper)

Headless Chromium capture of any public HTTP/HTTPS URL or raw HTML string to PNG, JPEG, WebP or PDF with direct Apify Key-Value Store URLs and 15-field JSON metadata per capture (`url`, `finalUrl`, `title`, `statusCode`, `format`, `device`, `viewportWidth`, `viewportHeight`, `fullPage`, `colorScheme`, `sizeBytes`, `durationMs`, `screenshotKey`, `screenshotUrl`, `capturedAt`). Supports custom viewport height, CSS `selector` and `clip` region capture, desktop/mobile/tablet/custom presets, light/dark mode, default ad and cookie-banner blocking, full-page sticky-header neutralization (`unstickHeaders`), color emoji fonts and SSRF protection (blocks loopback, RFC1918 and cloud metadata IPs). Up to 200 captures per run (`maxItems`, default 50). From $1.20 per 1,000 captures on Gold ($1.50 on Free) plus $0.00005 per GB run start; $0 charged on invalid or failed URLs. No target-site login required.

### Bitfinex Tickers List Scraper: All Tickers as JSON

Bitfinex tickers ALL as JSON rows: symbol, bid, ask, order sizes, last price and daily change.

```
https://mcp.apify.com/?tools=benthepythondev/bitfinex-tickers-list-scraper
```

- [Bitfinex Tickers List Scraper](https://apify.com/benthepythondev/bitfinex-tickers-list-scraper)

Reads the public Bitfinex `https://api-pub.bitfinex.com/v2/tickers?symbols=ALL` feed once per run and writes one flat row per ticker with `value` (pair symbol, e.g. `tBTCUSD`), `value_2` (bid), `value_3` (bid size), `value_4` (ask), `value_5` (ask size), `value_6` (daily change), `value_7` (daily change relative, a fraction), `value_8` (last price), `source` and `scraped_at`. No Bitfinex account or API key. `maxResults` is 1 to 1000 (default 3); the feed returned 334 tickers on 2026-12-25 (290 trading pairs and 44 funding tickers with a different 18-value layout), so a larger limit also includes funding rows mapped to those same positional fields. From $2.00 per 1,000 results on Gold ($2.50 on Free) plus a $0.00005 per GB run start. Independent tool, not affiliated with Bitfinex; Bitfinex Market Data Terms restrict redistribution without written consent.

### Hirist Jobs Scraper: India Tech Jobs, Skills & Monitor

Scrape Hirist.tech India IT jobs: skills, salary LPA, applicants, ratings, monitor as JSON.

```
https://mcp.apify.com/?tools=benthepythondev/hirist-jobs-scraper
```

- [Hirist Jobs Scraper - India Tech Jobs, Skills & Monitor](https://apify.com/benthepythondev/hirist-jobs-scraper)

Reads public hirist.tech job pages without login: one row per job with job id and URL, title, designation, company and domain, category, locations, work-from-home flag, experience range, salary LPA when disclosed, applicants, views, recruiter designation and action count, mandatory and optional skills, AmbitionBox rating, posted date, and description text and HTML. Inputs: `mode` (`search`, `skillTag`, `category`, `allJobs`, `urls`; default `search`), `keywords`, `categories`, `locations`, `searchUrls`, `jobUrls`, experience range, `postedWithinDays`, `remoteOnly`, `onlyWithSalary`, `maxApplicants`, `minCompanyRating`, `excludeAtsJobs`, `includeJobDetails`, `maxJobs` (1 to 10,000, default 25), `onlyNewJobs` and `monitorName`; no required fields. A live MCP call on 2026-12-25 returned 1 row with 44 fields in 4.7 seconds. Pay per saved job, with empty searches and already-seen monitor jobs not charged: the Store page shows the price in force; $1.10 per 1,000 jobs on Free ($0.88 on Gold) plus $0.005 per run start is scheduled to start 2027-01-08. Independent tool, not affiliated with Info Edge (India) Limited.

### Instahyre Jobs Scraper: India Tech Jobs & Posted Dates

India tech jobs from Instahyre as JSON: posting dates, descriptions, skills, experience, ratings.

```
https://mcp.apify.com/?tools=benthepythondev/instahyre-jobs-scraper
```

- [Instahyre Jobs Scraper - India Tech Jobs & Posted Dates](https://apify.com/benthepythondev/instahyre-jobs-scraper)

Reads Instahyre's public job search API and public job and company pages with no login, cookies, proxy or browser. Each row carries 53 fields including `jobId`, `title`, `companyName`, `jobUrl`, `postedDate` and `daysSincePosted` from the job page's JSON-LD `datePosted`, `locations`, `skills`, `experienceMinYears`, `experienceMaxYears`, `experienceText`, `recruiterName`, `recruiterTitle`, `description`, `companyRating`, `companyRatings` (overall, culture, work-life balance, compensation, career, diversity, recommend), `companyEmployees`, `companyFounded`, `companyWebsite`, `companyLinkedin`, `internshipStipend`, `isActive` and `isClosed`. No input is required: when no search filter is given, `skills` and `locations` (including "Work From Home") default to python and Bangalore, `postedWithin` filters from past24Hours to past3Months, `minCompanyRating` filters by Glassdoor overall rating, `onlyNew` stores seen job IDs under `monitorStateName` and skips billed repeats, and `maxJobs` is 1 to 25000 (default 20). From $0.60 per 1,000 job postings on Gold ($0.75 on Free) plus a $0.005 Actor start; duplicate, empty and invalid runs are not charged. Independent tool, not affiliated with Instahyre; Instahyre Terms of Use restrict automated collection and commercial use without written permission.

### Frankfurter Latest List2 Scraper: EUR FX Rates JSON

Frankfurter latest FX row as JSON: EUR base, 11 currency rates, date, source and scraped_at.

```
https://mcp.apify.com/?tools=benthepythondev/frankfurter-latest-list2-scraper
```

- [Frankfurter Latest List2 Scraper](https://apify.com/benthepythondev/frankfurter-latest-list2-scraper)

Reads the public Frankfurter latest endpoint (`https://api.frankfurter.app/latest`, which redirects to `https://api.frankfurter.dev/v1/latest`) once per run and saves one flat row with `date`, `base` (EUR), `amount` (1), 11 currency rates (`aud`, `brl`, `cad`, `chf`, `cny`, `czk`, `dkk`, `gbp`, `hkd`, `huf`, `idr`), `source` and `scraped_at`. No Frankfurter login or API key. `maxResults` is 1 to 1000 (default 3), but the latest endpoint returns one snapshot, so a run saves one row; the upstream snapshot carried 30 currencies on 2026-12-25 and the Actor keeps these 11. A live MCP call on 2026-12-25 returned 1 row with 16 fields in 2.7 seconds (run `1OJBbxCjZIKfF1a8a`). From $2.00 per 1,000 results on Gold ($2.50 on Free) plus a $0.00005 per GB run start. Independent tool, not affiliated with Frankfurter; the Frankfurter FAQ answers "Is the API free for commercial use?" with "Yes, including in paid products and the reports and exports they produce."


### Hacker News Newstories Scraper: New Story IDs JSON

Hacker News newest story IDs in feed order as JSON: value, source, scraped_at.

```
https://mcp.apify.com/?tools=benthepythondev/hacker-news-newstories-scraper
```

- [Hacker News Newstories Scraper](https://apify.com/benthepythondev/hacker-news-newstories-scraper)

Reads the official Hacker News Firebase API newstories feed (`https://hacker-news.firebaseio.com/v0/newstories.json`) once per run and writes one flat row per story ID: `value` (the numeric HN story ID), `source` (`HN newstories`) and `scraped_at` (UTC ISO timestamp). No Hacker News login or API key. `maxResults` is 1 to 1000 (default 3); the feed returned 500 IDs on 2026-12-25 in newest-first order, so one run saves at most 500 rows. This Actor returns IDs only, not titles, scores or URLs: fetch details for an ID from `https://hacker-news.firebaseio.com/v0/item/<id>.json`. From $2.40 per 1,000 results on Gold ($3.00 on Free) plus a $0.00005 per GB run start; a default 3-row run costs about $0.00905 at Free list prices. A live MCP call on 2026-12-25 returned 3 rows in 3.7 s (run `D9yCIsJ0b3mGvuOvR`). Independent tool, not affiliated with Y Combinator or Hacker News; Hacker News' public API documentation is at https://github.com/HackerNews/API.

### Hacker News Topstories Scraper: Front Page Story IDs

Hacker News topstory IDs in front-page order as JSON: value, source, scraped_at. No API key.

```
https://mcp.apify.com/?tools=benthepythondev/hacker-news-topstories-scraper
```

- [Hacker News Topstories Scraper](https://apify.com/benthepythondev/hacker-news-topstories-scraper)

Reads the official public Hacker News API endpoint `https://hacker-news.firebaseio.com/v0/topstories.json` once per run with no login, cookies or API key and saves one flat row per topstory ID in front-page rank order: `value` (the integer item ID), `source` (`HN topstories`) and `scraped_at` (ISO 8601 UTC). The feed held 500 IDs on 2026-12-25, so one run saves at most 500; `maxResults` is 1 to 1000 (default 3). Rows carry IDs only, not titles, URLs or scores; resolve each ID with `https://hacker-news.firebaseio.com/v0/item/<id>.json` or open `https://news.ycombinator.com/item?id=<id>`. A live MCP call on 2026-12-25 returned 3 rows in 2.8 seconds (run `dqaoknAnWmR6LeijY`). From $2.40 per 1,000 results on Gold ($3.00 on Free) plus a $0.00005 per GB run start. Independent tool, not affiliated with Y Combinator, Hacker News or Firebase; Hacker News content belongs to Y Combinator and the Hacker News community, and Y Combinator's Terms of Use restrict scraping and commercial use of Site Content without express authorization.

### Open Food Facts Product Intelligence: Nutrition & Health Scores

Open Food Facts nutrition, ingredients, allergens, Nutri-Score, NOVA and health score as JSON.

```
https://mcp.apify.com/?tools=benthepythondev/open-food-facts-product-intelligence
```

- [🥫 Open Food Facts Intelligence - Nutrition + AI](https://apify.com/benthepythondev/open-food-facts-product-intelligence)

Reads the public Open Food Facts product API by barcode (`barcodes`) or keyword (`searchQuery`) with no Open Food Facts login or API key. Each row carries 22 fields including `barcode`, `product_name`, `brands`, `categories`, `countries`, `ingredients_text`, `allergens`, `nutrition_grade` (A to E), `nova_group` (1 to 4), `ecoscore_grade`, `additives_count`, eight per-100 g nutrients (`energy_kcal_100g`, `fat_100g`, `saturated_fat_100g`, `carbohydrates_100g`, `sugars_100g`, `proteins_100g`, `salt_100g`, `fiber_100g`), `image_url`, `image_nutrition_url` and `health_score` (0 to 100 from Nutri-Score, NOVA, Eco-Score, allergens and additives). Filters: `minNutritionGrade`, `maxNovaGroup`, `excludeAllergens`; `maxResults` 1 to 1000 (default 100); `includeHealthScore` default true. A live MCP barcode lookup on 2026-12-25 returned 1 row (Nutella, EAN 3017620422003) with 22 fields in 3.8 s (run `mzbBRXQyQWkp8C5ue`). From $16.00 per 1,000 results on Gold ($20.00 on Free) plus a $0.00005 per GB run start (the 4 GB default run charges 4 start events, $0.0002 per run on Free). Open Food Facts data is ODbL 1.0, contents DbCL 1.0 and images CC BY-SA; attribution is required. Independent tool, not affiliated with Open Food Facts.

### Dice.com Jobs Scraper: US Tech Jobs with Salary

US Dice.com tech jobs as JSON: title, company, salary range, remote flag, ISO post date.

```
https://mcp.apify.com/?tools=benthepythondev/dice-jobs-scraper
```

- [💻 Dice.com Jobs Scraper - Tech Jobs with Salary](https://apify.com/benthepythondev/dice-jobs-scraper)

Reads Dice.com job search results and each job detail page's JSON-LD for a search query and location, saving one row per job with 14 fields: `job_id`, `job_title`, `company_name`, `job_description` (listing summary text), `location`, `remote_flag`, `employment_type`, `salary_min`, `salary_max`, `posted_date` (ISO 8601 from the job page's JSON-LD when present), `posted_date_text`, `job_url`, `source` (`Dice`) and `scraped_at`. Inputs: `searchQuery` (default `devops engineer`), `location` (default `United States`), `postedDate` enum `ONE`, `THREE`, `SEVEN` (default `SEVEN`), `maxPages` 1 to 20 (default 5), `maxResults` 1 to 1000 (default 100) and `remoteOnly` default false; no required fields. A live MCP call on 2026-12-25 returned 3 jobs with 14 fields in 40.6 seconds (run `e6yhyox1VgofmWv3W`). From $2.40 per 1,000 results on Gold ($3.00 on Free) plus a $0.00005 per GB run start (the 4 GB default run charges 4 start events, $0.0002 per run on Free). Independent tool, not affiliated with Dice or DHI Group; Dice's Terms and Conditions of Service prohibit robots, spiders, data mining, resale and commercial use of Site content without prior written authorization.

### Open Tree Taxonomy Scraper: Taxonomic Name Matching

Match scientific names to Open Tree of Life OTT IDs, rank, tax sources and synonym flags.

```
https://mcp.apify.com/?tools=benthepythondev/opentree-taxonomy-scraper
```

- [Open Tree Taxonomy Scraper - Name Matching](https://apify.com/benthepythondev/opentree-taxonomy-scraper)

Reads the public Open Tree of Life TNRS `match_names` API with no login, cookie, API key or proxy. Each row carries 11 keys: `search_name`, `matched_name`, `unique_name`, `ott_id`, `rank`, `taxonomic_sources`, `is_synonym`, `is_approximate_match`, `nomenclature_code`, `source` and `scraped_at`; `nomenclature_code` was null in live rows because TNRS returns that code on the match object and the Actor reads it from the taxon object. Inputs: `names` (array of up to 100 scientific names, default `["wolf","oak","human"]`) and `maxResults` 1 to 1000 (default 3); no required fields. Scientific names return matched OTT IDs, for example a live MCP call on 2026-12-25 returned Canis lupus OTT 247341, Quercus robur OTT 239659 and Homo sapiens OTT 770315 in 3.756 s (run `1CwwClUZ7VB1MRG3i`), while the common-name defaults returned null match fields in 3 rows (run `ojdRJztulMBJXIUZf`). From $1.20 per 1,000 results on Gold ($1.50 on Free) plus a $0.00005 per GB Actor start. Independent tool, not affiliated with Open Tree of Life; Open Tree of Life data is published under a CC0 public domain dedication where not limited by pre-existing terms of use.

### Colombia Datos Packages Scraper: datos.gov.co Catalog JSON

datos.gov.co dataset catalog records as JSON: id, name, description, owner, table and type.

```
https://mcp.apify.com/?tools=benthepythondev/colombia-datos-packages-scraper
```

- [Colombia Datos Packages Scraper](https://apify.com/benthepythondev/colombia-datos-packages-scraper)

Reads the public datos.gov.co Socrata catalog endpoint `https://www.datos.gov.co/api/views.json` with no datos.gov.co login, cookie or API key and saves one flat row per catalog dataset with 16 fields: `id`, `owner_id`, `tableauthor_id`, `name`, `description`, `type`, `tableauthor_type`, `grants_type`, `category`, `oid`, `locked`, `tableid`, `source`, `scraped_at`, `flags` and `rights`. Inputs: `query` (optional case-insensitive filter on the fetched rows) and `maxResults` 1 to 1000 (default 3); the Actor requests `limit=maxResults` and filters those rows in memory, so a query only matches the first `maxResults` catalog entries. A live MCP call on 2026-12-25 returned 3 rows in 25.0 s (run `gWSTflYtlkWyaaeTG`). From $2.00 per 1,000 results on Gold ($2.50 on Free) plus a $0.00005 Actor start (the 512 MB default charges one start event, $0.00005). datos.gov.co terms require the citation "Fuente: Portal de Datos Abiertos www.datos.gov.co" and the last update date when present; rows keep `source` and `scraped_at`. Independent tool, not affiliated with MinTIC or datos.gov.co.

### Launch Library 2 Upcoming Launches Scraper: 16 Fields

Upcoming space launches as JSON: 16 fields for rocket, pad, mission, orbit and status.

```
https://mcp.apify.com/?tools=benthepythondev/launchlibrary-upcoming-scraper
```

- [Launch Library 2 Upcoming Launches Scraper](https://apify.com/benthepythondev/launchlibrary-upcoming-scraper)

Reads the public Launch Library 2 upcoming launch endpoint `https://ll.thespacedevs.com/2.2.0/launch/upcoming/` with no login, cookie, API key or proxy and saves one flat row per upcoming space launch with 16 fields: `id`, `pad_id`, `rocket_id`, `status_id`, `mission_id`, `net_precision_id`, `launch_service_provider_id`, `program_id`, `location_id`, `orbit_id`, `configuration_id`, `name`, `pad_name`, `status_name`, `source` and `scraped_at`. The only input is `maxResults` 1 to 1000 (default 3); one request is sent, and Launch Library 2 caps one page at 100 records, so values above 100 save up to 100 rows. Launch Library 2 reported 469 upcoming launches on 2026-12-25; a live MCP call on 2026-12-25 returned 3 rows (Long March 4B | Unknown Payload, Falcon 9 Block 5 | Starlink Group 15-21 and Smart Dragon 3 | Geely Constellation Group 07?) in 2.537 s (run `S5hOThqu9N4S3DwZt`, dataset `bAZlur660xRYJitW1`). From $2.00 per 1,000 results on Gold ($2.50 on Free) plus a $0.00005 per GB Actor start (the 512 MB default charges one start event, $0.00005). Independent tool, not affiliated with The Space Devs; Launch Library 2 data is free to access at 15 calls per hour per IP without a key and no separate license or terms page was found.

Besides the scrapers, Apify's server adds four helpers to every set: read a run, read its dataset, read a stored record, stop a run.

### USDA FoodData Scraper: Nutrition & Branded Foods

Search USDA FoodData Central: food IDs, descriptions, brands, ingredients, categories, nutrients.

```
https://mcp.apify.com/?tools=benthepythondev/usda-fooddata-scraper
```

- [USDA FoodData Scraper - Nutrition and Branded Foods](https://apify.com/benthepythondev/usda-fooddata-scraper)

### Inmuebles24 Scraper: Mexico Real Estate Listings

Inmuebles24 Mexico property listings: price, area, rooms, coordinates, agency phone.

```
https://mcp.apify.com/?tools=benthepythondev/inmuebles24-scraper
```

- [Inmuebles24 Scraper - Mexico Real Estate](https://apify.com/benthepythondev/inmuebles24-scraper)

### Arbeitnow EU Jobs Scraper: Tech & Remote Jobs

Arbeitnow EU jobs as JSON: title, company, location, remote flag, tags, description and apply URL.

```
https://mcp.apify.com/?tools=benthepythondev/eu-jobs-intelligence
```

- [🇪🇺 Arbeitnow EU Jobs Scraper - Tech & Remote Jobs](https://apify.com/benthepythondev/eu-jobs-intelligence)

### CISA Cyber Advisories Scraper: Cybersecurity & ICS Advisories

CISA cybersecurity advisories as JSON: title, url, description, published_at, guid and source.

```
https://mcp.apify.com/?tools=benthepythondev/cisa-cyber-advisories-scraper
```

- [CISA Cyber Advisories Scraper](https://apify.com/benthepythondev/cisa-cyber-advisories-scraper)

### Lamudi Property Scraper - Philippines Real Estate

Scrape Lamudi Philippines property listings: price, beds, area, coordinates, agency phone.

```
https://mcp.apify.com/?tools=benthepythondev/lamudi-property-scraper
```

- [Lamudi Property Scraper - Philippines Real Estate](https://apify.com/benthepythondev/lamudi-property-scraper)

## Hosted servers

Fifteen hosted servers run on our side behind [MCPize](https://mcpize.com), which handles keys and billing: a free plan with 25 to 100 calls a month, then Pro $9 and Business $29 tiers for higher volume. SocialBlade Creator Stats, Ad Library Intelligence, Business Data and Reddit Buying-Intent also take keyless x402 pay-per-call at $0.01 USDC on Base per tool call (no account or API key). Other servers need a key from the server's page, sent as `Authorization: Bearer <key>`.

### [SocialBlade Creator Stats](https://mcpize.com/mcp/socialblade-creator-stats)

SocialBlade stats: get_creator_stats, get_top_creators, 10 profiles/call, $0.01 x402; Free 50/mo. YouTube, TikTok and Twitch creator grade, ranks, ~15-day daily history, 7/30/90-day gains and spike dates; Instagram current numbers without daily history; spike flags are not fake-follower scores; 18 read-only tools. Pro $9/1,111 calls, Business $29/3,580 calls, or keyless x402 pay-per-call at $0.01 USDC on Base per call (no account or API key). Docs: https://mcpize.com/mcp/socialblade-creator-stats

```
https://socialblade-creator-stats.mcpize.run/mcp
```

### [Ad Library Intelligence](https://mcpize.com/mcp/ad-library-intelligence)

Meta, Google & LinkedIn competitor ads plus ads.txt. 8 tools, $0.01 x402 or Free 100/mo.

```
https://ad-library-intelligence.mcpize.run/mcp
```

### [Business Data: Open Data, Crypto & Startups](https://mcpize.com/mcp/business-open-data-crypto)

Crypto, Bitcoin, FX, open data, startups & SourceForge software. 19 tools, $0.01 x402.

```
https://business-open-data-crypto.mcpize.run/mcp
```

### [Reddit: Posts, Search, Comments & History](https://mcpize.com/mcp/reddit-posts-search-comments)

Reddit posts, nested Reddit comments, date-range search and archive history back to 2008.

```
https://reddit-posts-search-comments.mcpize.run/mcp
```

### [Jobs Data Intelligence](https://mcpize.com/mcp/jobs-data-intelligence)

20 job tools: Greenhouse, Ashby, Workday, Wellfound, relocation. 50 free/mo.

```
https://jobs-data-intelligence.mcpize.run/mcp
```

### [Real Estate Listings](https://mcpize.com/mcp/real-estate-listings)

20 real estate tools: Zillow, Realtor.com, Redfin, rentals, EU portals. 50 free/mo.

```
https://real-estate-listings.mcpize.run/mcp
```

20 tools: Zillow homes and property records, Realtor.com, Redfin, RentCafe, Zumper, PadMapper, HotPads, Apartments.com, Craigslist, Kijiji, Airbnb and 8 portals in Europe, the UAE and Argentina. Free 50 calls/month, pay-as-you-go $0.013/call, Pro $9/1,063 calls, Business $29/3,427 calls. No login.

Config:

```json
{"mcpServers":{"real-estate-listings":{"type":"http","url":"https://real-estate-listings.mcpize.run/mcp","headers":{"Authorization":"Bearer YOUR_MCPIZE_KEY"}}}}
```

Example prompts: (1) Find 2-bedroom apartments for rent in Austin, TX from Zillow, HotPads and Apartments.com. (2) Get full Zillow property details and rent Zestimate for 7706 Cloudberry Cir, Austin, TX 78745. (3) Show homes for sale on Realtor.com and Zillow in 78704, Austin, TX with at least 3 bedrooms.

Real sample result (2026-12-24, search_hotpads_rentals, first row, trimmed): `{"source":"hotpads.com","listing_id":"skdua3","name":"Parmer Place","address":"12101 Dessau Rd, Austin, TX 78754","price_min":1307,"price_max":6670,"beds_min":1,"beds_max":3,"baths_min":1,"baths_max":2,"property_type":"large","units_available":5,"lead_score":60}`

### [Reddit Archive: Historical Posts & Comments](https://mcpize.com/mcp/reddit-archive-history)

Historical Reddit posts, threads and comments by UTC date window back to 2008 from public archives.

```
https://reddit-archive-history.mcpize.run/mcp
```

### [Reviews & Travel Data](https://mcpize.com/mcp/reviews-and-travel-data)

16 tools: App Store, Google Play, Tripadvisor reviews, flights, METAR. 50 free/mo.

```
https://reviews-and-travel-data.mcpize.run/mcp
```

### [Leads & Company Data](https://mcpize.com/mcp/leads-company-data)

20 lead tools: Google Maps emails, website contacts, tech stack, LinkedIn. 50 free/mo.

```
https://leads-company-data.mcpize.run/mcp
```

### [Cars Data Intelligence: Vehicle Listings & Auctions](https://mcpize.com/mcp/cars-data-intelligence)

Cars.com, IAAI salvage and AutoScout24 car listings as JSON. 3 tools, 50 free/mo.

```
https://cars-data-intelligence.mcpize.run/mcp
```

### [Shopping Prices & Listings: Amazon, Walmart, TikTok Shop, Vinted & More](https://mcpize.com/mcp/shopping-prices-listings)

12 shopping tools: Amazon, Walmart, TikTok Shop, Vinted listings as JSON. 50 free/mo.

```
https://shopping-prices-listings.mcpize.run/mcp
```

### [Reddit Buying-Intent & Competitor-Burn Lead Radar](https://mcpize.com/mcp/reddit-buying-intent-radar)

Reddit buying-intent and competitor-burn leads as JSON. 2 tools, $0.01 x402, 25 free/mo.

```
https://reddit-buying-intent-radar.mcpize.run/mcp
```

### [Threads User Posts History](https://mcpize.com/mcp/threads-user-posts-history)

Public Meta Threads posts, replies and reposts by UTC date. No login.

```
https://threads-user-posts-history.mcpize.run/mcp
```

### [Instagram Video & Reels Downloader MCP](https://mcpize.com/mcp/instagram-video-downloader-mcp)

Instagram post and reel details by URL, MP4 links and 19 more public data tools. Free 50/mo.

```
https://instagram-video-downloader-mcp.mcpize.run/mcp
```

### [More Tools 6: Meta Ad Shot Lists, Lead Radars, Traffic & Local Data](https://mcpize.com/mcp/more-tools-6)

12 growth tools: Meta ad shot lists, lead radars, traffic, permits and local data. Free 50/mo.

```
https://more-tools-6.mcpize.run/mcp
```

## Other hosted servers

### [RailWatch Change Monitors](https://alerts.listingrail.com/mcp/)

Hosted Streamable HTTP change-monitor MCP server at `https://alerts.listingrail.com/mcp`: real estate rent drops, Best Buy Open-Box price drops, job postings and 1688 price/MOQ changes as field-level diffs, delivered by email, Slack, Discord, Telegram or a signed webhook. Public discovery, sample diffs, pricing and free email watches need no API key; OAuth 2.1 is optional for account management. Free 3 watches, Starter $9/mo, Pro $29/mo, Agency $99/mo.

```
https://alerts.listingrail.com/mcp
```

Registry: `io.github.benthepythondev00/railwatch-change-monitors` · Glama: https://glama.ai/mcp/connectors/io.github.benthepythondev00/railwatch-change-monitors

### [Zyla API Hub Catalogue](https://listingrail.com/zyla/)

Hosted Streamable HTTP MCP wrapper for 38 Zyla API Hub data APIs (43 endpoints): Zillow and Redfin listings, HotPads and Zumper rentals, job boards, TikTok, Facebook, Instagram and Threads data, Best Buy prices, NHTSA recalls and more. One tool per endpoint plus the free `list_zyla_apis` tool; tools/call forwards your own Zyla API Hub key (Authorization: Bearer <key>) to the Zyla gateway and bills your Zyla plan.

```
https://listingrail.com/zyla/mcp
```

Registry: `io.github.benthepythondev00/zyla-api-hub` · Catalogue: https://listingrail.com/zyla/

## Questions

Open an issue here, or on the page of the scraper in the Apify Store.
