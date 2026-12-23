---
name: negative-keywords
description: Mine and manage negative keywords from search-term reports to stop wasted spend, and detect match-type bleed and cross-campaign conflicts. Use when a user wants to cut wasted spend, clean up search terms, build negative lists, or fix irrelevant clicks on Google or Microsoft Ads.
---

# Negative Keywords

> **No sign-in needed to start.** If Synter tools are not connected, follow the **try** skill: analyze the user's pasted export or the labeled sample account. Account checks and tool calls below apply once Synter is connected.

Negatives are how a Search campaign stops paying for the wrong clicks. They matter as much as the keywords themselves. Reads do not require approval; adding negatives is a change for the account owner to make in the platform.

Confirm the account: `list_connected_accounts`.

## 1. Read the search-term report

Use `research_campaign_opportunity` and available `pull_google_ads_performance` or `pull_microsoft_ads_performance` history. Request a platform search-term export if query-level detail is missing. Separate observed converting queries from proposed keywords; do not invent query performance.

## 2. Categorize

- **Wasteful:** spend, no conversions, clearly off-topic. Recommend as negatives.
- **Ambiguous:** some signal, unclear intent. Watch before cutting.
- **Bleed:** broad or phrase keywords matching queries they should not. Tighten match types or add negatives to contain them.
- **Cross-campaign conflict:** the same query served by two campaigns competing against each other. Resolve with campaign-level negatives so each campaign owns its intent.

## 3. Choose the level

Add negatives at ad-group level for surgical fixes, campaign level for account-wide junk, and use shared negative lists for terms every campaign should exclude.

## 4. Hand off

Recommend the negatives, the level, and the evidence, and hand them to the account owner to add in the platform. Re-pull the search-term report after a few days to verify the waste stopped.

## Rules

- Pair every keyword expansion with negatives; expansion without negatives leaks budget.
- Do not negate a term that has converted, even once, without checking the numbers.
- Report the recommended negatives, the level, and the spend they were burning.
