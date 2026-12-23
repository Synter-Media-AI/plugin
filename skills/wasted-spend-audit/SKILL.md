---
name: wasted-spend-audit
description: "Find zero-conversion spend, irrelevant search-term leakage, and structural budget drains using GAQL, structure audits, and cross-platform performance reads. Use when a user asks where ad spend is wasted, how to cut CPA fast, or wants a negative-keyword and bleed audit."
---

# Wasted Spend Audit

Pinpoint every dollar burning without return across connected ad accounts so you can cut bleed before touching working campaigns. Reads only; pausing campaigns or adding negative keywords happens in the ad platform UI or the full Synter product at https://synterai.com.

## 1. Confirm accounts and rule out broken tracking

Call `list_connected_accounts` and confirm **Platform**, **Account Name**, and **Account ID**.

Before calling zero-conversion spend wasteful, inspect `get_pixel_health` and `ga4_get_report` (after `ga4_get_properties` if GA4 is connected). If conversion tags stopped firing or tracking is unverified, flag the measurement fault first so you do not recommend cutting a profitable campaign.

## 2. Pull spend and query-level waste

Use a clean 14-day or 30-day window so single-day noise does not distort the audit:

- **Google Ads structure and GAQL:** Run `audit_account_structure` and `pull_google_ads_performance`. Use `run_gaql_query` (checking the tool schema for exact resource and metric fields) to pull zero-conversion campaigns, ad groups, keywords, and search-term spend sorted by cost descending.
- **Cross-channel spend bleed:** Pull `pull_meta_ads_performance`, `pull_linkedin_ads_performance`, `pull_microsoft_ads_performance`, `pull_reddit_ads_performance`, and `list_campaigns` for every connected platform. If query-level breakdowns are unavailable on a channel, request a platform export rather than guessing terms.

## 3. Categorize recoverable waste

Group confirmed waste into four buckets ranked by monthly dollar savings:

1. **Irrelevant search terms:** Off-intent queries spending without conversions. Recommend exact or phrase negatives at ad-group, campaign, or shared-list level (see **negative-keywords**).
2. **Zero-conversion campaigns and ad groups:** Entities that have spent at least 2x target CPA (or a clear multi-week spend floor) with zero conversions and confirmed working tracking.
3. **Broad-match and overlap bleed:** Broad keywords or competing campaigns bidding on the same intent and inflating CPC (see **campaign-structure-auditor**).
4. **Measurement blind spots:** High-spend campaigns with unverified conversion tracking or missing UTMs (`utm_source`, `utm_medium`, `utm_campaign`). Flag as tracking fixes, not automatic pauses.

## 4. Deliver the savings plan

Output:

- **Total recoverable waste:** Observed dollar amount over the audit window and annualized monthly run rate.
- **Ranked waste table:** Platform, Account Name, Account ID, Campaign or Search Term, Spend, Clicks, Conversions, Waste Category, and Recommended Fix.
- **Hand-off checklist:** Exact negatives to add, campaigns to pause or cap, and structural fixes for the account owner to execute in the platform UI or in the full Synter product at https://synterai.com.

## Rules

- Cite real campaign IDs, account IDs, and observed spend from tool outputs; never invent search terms or waste figures.
- Never recommend negating a query or pausing a campaign that has converted without showing its full CPA and attribution picture.
- Always distinguish confirmed zero-conversion waste from unverified tracking gaps.
