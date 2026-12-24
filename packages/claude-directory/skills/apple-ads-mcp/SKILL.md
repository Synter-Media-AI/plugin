---
name: apple-ads-mcp
description: "Audit Apple Search Ads accounts, campaigns, ad groups, keyword bids, and performance via Synter MCP (read-only)."
---

# Apple Search Ads (Read-Only MCP)

Inspect Apple Search Ads campaigns, ad groups, keywords, and efficiency across connected App Store accounts. This plugin surface is read-only; live bid or budget updates run in the full Synter product at https://synterai.com/pricing.

## Workflow

1. Confirm workspace and connection with `list_connected_accounts` and `apple_ads_get_accounts`.
2. Pull structure with `apple_ads_get_campaigns` and `apple_ads_get_ad_groups`.
3. Pull keyword coverage and performance with `apple_ads_get_keywords` and `apple_ads_get_performance` over a stated date range.
4. Compare blended CPA, taps, installs, and spend against other acquisition channels via `get_paid_media_report`.

## Output Checklist

- Workspace, org/account name, and exact date window.
- Campaign and ad-group table (spend, impressions, taps, installs, CPT, CPA, conversion rate).
- Brand vs non-brand vs competitor keyword separation, highlighting zero-install spend and missing negative keyword candidates.
- Prioritized recommendations handed off to the account owner (no live changes made from this read-only surface).
