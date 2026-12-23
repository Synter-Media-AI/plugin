---
name: try
description: "Try Synter with no account or sign-in: analyze a pasted or attached ad platform export, or explore a clearly labeled sample account. Use when the user has not connected Synter, sign-in failed, or they want to see what Synter does before connecting anything."
---

# Try Synter without an account

Every Synter skill works before sign-in. Pick the best data source available, in this order, and say which one you are using at the top of the answer.

1. **Live data (signed in).** If Synter tools are connected and authorized, use them as the other skills describe.
2. **The user's own export.** If the user pasted a table or attached a CSV or spreadsheet, analyze that. This mode does not call Synter's servers.
3. **The sample account below.** If there is no export, offer the sample account. Label every table and conclusion as **SAMPLE DATA**.

Never block on sign-in. Never ask for passwords, API keys, or tokens. Offer the **connect** skill once, at the end, when live data would answer something the export or sample cannot (fresh numbers, more accounts, tracking diagnostics).

## Working from an export

- State what the export contains: platform, date range, currency, and columns. Use the currency and dates exactly as given; if the export does not say, say it is unknown.
- Compute derived metrics yourself (CTR = clicks / impressions, CPC = spend / clicks, CPA = spend / conversions, ROAS = conversion value / spend) and show the formula once.
- Never invent a metric the export does not contain. Name the missing column and what it would unlock.
- Treat the export as a snapshot: you cannot verify tracking, account settings, or anything outside the file.

### How to get an export

Menu names vary by account and change over time; these are the usual paths.

- **Google Ads:** Campaigns view, pick a date range, then Download as CSV. For trends, add the Day segment. For wasted spend, also download the Search terms report.
- **Meta Ads Manager:** Campaigns or Ads tab, pick a date range, then Export table data as CSV. Include Amount spent, Impressions, Frequency, Link clicks, Results, and conversion value if tracked.
- **LinkedIn Campaign Manager:** Campaigns tab, pick a date range, then Export as CSV.
- **Microsoft, Reddit, TikTok, Amazon, and others:** any campaign-level CSV with spend, impressions, clicks, conversions, and conversion value works.

Useful columns: campaign, date or day, spend, impressions, clicks, conversions, conversion value. Search terms, frequency, and placement columns unlock deeper audits.

## Sample account: Northwind Outdoor (SAMPLE DATA)

A fictional outdoor-gear retailer. All figures are synthetic, in USD, and exist only to demonstrate the skills. Do not present them as benchmarks or real results.

### Campaigns: last 7 days vs prior 7 days

| Platform | Campaign | Spend | Prior spend | Clicks | Prior clicks | Impressions | Prior impressions | Conversions | Prior conv. | Conv. value | Prior value |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Google Ads | G-Brand Search | 1,240 | 1,180 | 2,150 | 2,080 | 9,800 | 9,500 | 172 | 165 | 15,480 | 14,850 |
| Google Ads | G-NonBrand Search | 3,860 | 2,410 | 2,940 | 2,310 | 61,000 | 48,000 | 58 | 61 | 6,380 | 6,710 |
| Google Ads | G-PMax | 2,700 | 2,650 | 3,100 | 3,020 | 240,000 | 236,000 | 96 | 94 | 10,560 | 10,340 |
| Meta | M-Prospecting Video | 2,950 | 2,900 | 3,280 | 4,350 | 410,000 | 395,000 | 61 | 88 | 5,490 | 7,920 |
| Meta | M-Retargeting | 980 | 960 | 1,410 | 1,380 | 88,000 | 86,000 | 74 | 71 | 7,770 | 7,455 |
| LinkedIn | L-ABM Decision Makers | 1,800 | 1,750 | 310 | 298 | 52,000 | 50,500 | 9 (leads) | 8 (leads) | not tracked | not tracked |

Meta frequency, last 7 days vs prior: M-Prospecting Video 4.8 vs 3.1; M-Retargeting 2.2 vs 2.1.

### G-NonBrand Search: daily spend, days 1 to 14

| Day | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Spend | 338 | 351 | 342 | 349 | 336 | 347 | 347 | 352 | 361 | 348 | 602 | 694 | 731 | 772 |

Days 1 to 7 are the prior week; days 8 to 14 are the last 7 days.

### G-NonBrand Search: top search terms, last 7 days

| Search term | Spend | Clicks | Conversions |
| --- | --- | --- | --- |
| hiking boots | 690 | 540 | 19 |
| waterproof hiking boots women | 520 | 360 | 14 |
| best trail running shoes | 466 | 410 | 2 |
| free hiking boots | 412 | 380 | 0 |
| hiking boots repair near me | 298 | 255 | 0 |
| northwind boots jobs | 184 | 150 | 0 |

### What a good first pass finds (use to check your own reading)

- G-NonBrand spend rose about 60% while conversions fell; the jump starts on day 11, which looks like budget runaway or a match-type change, not a gradual trend.
- About 894 of that spend went to search terms with zero conversions and no purchase intent (free, repair, jobs): negative-keyword candidates.
- M-Prospecting Video shows fatigue: frequency up from 3.1 to 4.8, CTR down from about 1.10% to 0.80%, conversions down from 88 to 61 at flat spend.
- G-Brand and M-Retargeting are steady and efficient; LinkedIn reports leads only, so ROAS cannot be computed without CRM revenue.

## After the first answer

Suggest one next skill that fits what the user saw (**report**, **anomaly-detector**, **negative-keywords**, **creative-fatigue-detector**, **media-plan**). When they want their own live numbers, point to **connect**. This listing is read-only either way: recommendations are for the account owner to apply in the platform.
