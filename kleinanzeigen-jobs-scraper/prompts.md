# Ready-to-use prompts for Kleinanzeigen Jobs Scraper MCP

## 1. Local driver and logistics vacancies in Berlin
> Use `search_kleinanzeigen_jobs` with `keyword="fahrer"`, `locationCode="berlin"`, `radiusKm=20`, and `maxResults=25`. Return a table with job title, employer, PLZ, city, employment_type, salary_eur, and direct URL.

## 2. Part-time care and childcare roles (Teilzeit)
> Call `find_local_jobs_with_filters` with `keyword="erzieher"`, `locationCode="berlin"`, `employmentTypeContains="Teilzeit"`, and `maxResults=30`. List matching ads with employer name, PLZ, experience requirement, and listing link.

## 3. Salary-disclosed local job listings
> Call `find_local_jobs_with_filters` with `locationCode="10115"`, `radiusKm=25`, `requireSalary=true`, `minSalaryEur=2000`, and `maxResults=40`. Show every role that discloses pay in EUR alongside the employer and job category.

## 4. Direct Kleinanzeigen category URL scrape
> Use `scrape_kleinanzeigen_search_urls` on `["https://www.kleinanzeigen.de/s-jobs/berlin/c102l3331"]` with `maxResults=20` and `maxTotalChargeUsd=0.25`. Deduplicate by `ad_id` and highlight local SME employers hiring now.

## 5. Regional German local job market snapshot
> Run `summarize_kleinanzeigen_job_market` for `locationCode="muenchen"`, `radiusKm=30`, `maxResults=50`. Report total ads, unique local employers, salary disclosure percentage, employment type breakdown, and top categories.
