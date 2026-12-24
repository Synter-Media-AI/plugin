---
name: weekly-ad-review
description: "Run a Monday or scheduled weekly cross-channel ad review comparing week-over-week spend, conversions, CPA, ROAS, account edits, and wasted spend across all connected platforms. Use when a user asks for a weekly marketing recap, Monday ad check-in, or scheduled review."
---

# Weekly Ad Review

Deliver a structured week-over-week marketing performance review built for Monday standups or Claude Scheduled Tasks. Reads only; budget shifts, pauses, and bid updates happen in the ad platform UI or the full Synter product at https://synterai.com.

## 1. Confirm workspace, accounts, and comparison window

Call `get_connection_status` and `list_connected_accounts`. List **Platform**, **Account Name**, and **Account ID** before pulling figures.

No account connected yet? Paste a weekly ad-manager CSV export or dashboard screenshot for an instant WoW summary (see **csv-screenshot-ad-audit**), or connect read-only via `get_connect_link`.

Default to the last 7 complete days vs the prior 7 complete days (excluding today's partial day so pacing is not skewed).

## 2. Pull cross-channel WoW performance and change history

Gather a full picture before interpreting movement:

- **Cross-channel rollups:** `get_paid_media_report`, `get_account_spend_summary`, `get_daily_spend`, and `audit_campaign_waste`.
- **Platform performance (where connected):** `pull_google_ads_performance`, `pull_meta_ads_performance`, `pull_tiktok_ads_performance`, `pull_linkedin_ads_performance`, `pull_microsoft_ads_performance`, `pull_reddit_ads_performance`, `pull_x_ads_performance`, and `pull_amazon_ads_performance`.
- **What changed last week:** `get_account_changelog` to correlate CPA or spend swings with actual budget, bid, or creative edits, plus `list_campaign_guardrails` and `list_autonomous_schedules`.
- **Analytics and revenue truth:** `ga4_get_properties`, `ga4_get_report`, `shopify_get_sales_summary` (for e-commerce), `get_attribution`, `get_spend_reconciliation`, and `get_pixel_health`.

## 3. Synthesize the weekly narrative

Structure the review so an operator or exec can read it in two minutes:

1. **Executive headline:** Blended spend, conversions, CPA, ROAS or MER, and exact WoW percentage delta.
2. **Channel scorecard:** Platform, Account Name, Account ID, This Week Spend, WoW Delta, Conversions, CPA/ROAS, and Trend.
3. **Top 3 winners and top 3 drags:** Specific campaigns driving gains or burning budget (`audit_campaign_waste`), citing whether an account edit (`get_account_changelog`) or tracking shift (`get_pixel_health`) explains the move.
4. **Next week's 3 priorities:** Read-only recommendations (scale candidates via **kill-or-scale**, negative keywords via **wasted-spend-audit**, or creative refreshes) for the owner to apply in the platform UI or full Synter at https://synterai.com.

## Rules

- Exclude partial current-day numbers from WoW comparisons unless explicitly separated.
- Distinguish platform-claimed results from GA4 and Shopify ground truth.
- Never claim budgets, schedules, or guardrails were modified by this plugin.
