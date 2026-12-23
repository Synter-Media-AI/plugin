---
name: ecommerce-roas-audit
description: "Audit cross-channel e-commerce ROAS, blended MER, break-even margin, and purchase-event accuracy across Meta, Google, GA4 conversions, attribution, and spend reconciliation. Use when an e-commerce advertiser asks if ad spend is actually profitable or why platform ROAS disagrees with revenue."
---

# E-Commerce ROAS Audit

Reconcile platform-reported ROAS against real store margin, GA4 purchase conversions, and blended Marketing Efficiency Ratio (MER) so profitable growth is separated from over-claimed retargeting. Reads only; budget shifts and tracking fixes happen in the platform UI or the full Synter product at https://synterai.com.

## 1. Confirm accounts and unit economics

Call `list_connected_accounts` and confirm **Platform**, **Account Name**, and **Account ID**.

Ask for **gross margin percentage**, **average order value (AOV)**, and **return or fulfillment cost assumptions** if the user has not shared them. Never guess margin or invent revenue numbers.

## 2. Pull paid channel spend and revenue

Collect matching date ranges (typically last 7, 30, and prior 30 days) across every connected retail and paid channel:

- **Core paid channels:** `pull_google_ads_performance`, `pull_meta_ads_performance`, `pull_microsoft_ads_performance`, and `pull_reddit_ads_performance`.
- **Shopping and Performance Max detail:** Use `run_gaql_query` (following the returned tool schema) to separate Branded Search, Non-Brand Search, Shopping, and Performance Max performance inside Google Ads.
- **Marketplace and affiliate channels (when connected):** `ebay_ads_get_campaigns`, `ebay_ads_get_performance`, `impact_get_campaigns`, and `impact_get_performance`.

## 3. Reconcile against analytics and tracking truth

Platform dashboards double-count multi-touch orders. Cross-check with:

- **GA4 purchases:** `ga4_get_properties`, `ga4_get_conversions`, and `ga4_get_report` for observed purchase count and revenue by channel and campaign.
- **Cross-channel attribution and spend truth:** `get_attribution` for overlapping conversion credit and `get_spend_reconciliation` to verify billing-aligned spend totals.
- **Purchase deduplication health:** `get_pixel_health` to check whether browser pixel and server CAPI events share consistent `event_id`, `order_id`, and `transaction_id` identifiers (see **pixel-capi-auditor**).

## 4. Compute real profitability

Calculate and display both platform-reported and analytics-reconciled figures:

- **Break-even ROAS** = `1 / gross margin` (for example, 50% margin requires 2.0x ROAS just to break even).
- **Platform ROAS vs Reconciled ROAS** per channel and campaign type (Prospecting vs Retargeting vs Branded Search).
- **Blended MER** = total verified revenue divided by total paid ad spend.
- **Contribution Profit** = `(verified revenue * gross margin) - total ad spend`.

Flag classic e-commerce traps: high-ROAS retargeting or branded search masking unprofitable cold prospecting, duplicate purchase events inflating Meta or Google ROAS, and rising CPA on fatigued product creatives (see **creative-fatigue-detector**).

## 5. Deliver the audit and action plan

Present a channel profitability table, the exact revenue gap between platform dashboards and GA4, and 3 prioritized read-only recommendations (budget reallocation, brand/non-brand split, or deduplication repairs) for the owner to apply in the platform UI or full Synter at https://synterai.com.

## Rules

- Always state the margin assumption and attribution window beside every ROAS number.
- Distinguish platform-claimed revenue from GA4-verified revenue; never blend them silently.
- Report missing store revenue or disconnected analytics plainly rather than estimating figures.
