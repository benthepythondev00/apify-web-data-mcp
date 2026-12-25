# Ready-to-use prompts for StepStone Scraper MCP

## 1. DACH hiring companies lookup
> Use `search_stepstone_jobs` with `keyword="data engineer"`, `location="Berlin"`, `domain="www.stepstone.de"`, and `maxResults=25`. Return a table with job title, hiring company, location, posted date, work_from_home flag, and direct URL.

## 2. Remote-friendly European tech roles
> Call `find_remote_or_salary_jobs` with `keyword="python developer"`, `domain="www.stepstone.de"`, `maxResults=40`, and `requireWorkFromHome=true`. List every remote-friendly role and group them by hiring company.

## 3. Salary transparency check
> Call `find_remote_or_salary_jobs` with `keyword="product manager"`, `domain="www.stepstone.co.uk"`, `maxResults=50`, and `requireSalary=true`. Report every job that displays a salary range alongside the employer name and location.

## 4. Multi-country search URL scrape
> Use `scrape_stepstone_search_urls` on `["https://www.stepstone.de/jobs/data-engineer/in-Berlin", "https://www.stepstone.at/jobs/data-engineer/in-Wien"]` with `maxResults=20` and `maxTotalChargeUsd=0.25`. Deduplicate by `job_id` and highlight companies hiring in both cities.

## 5. Hiring market snapshot
> Run `summarize_stepstone_market` for `keyword="sap consultant"`, `domain="www.stepstone.de"`, `maxResults=50`. Summarize total open roles, unique employers, work-from-home share, salary disclosure share, and the top 5 hiring companies.
