---
name: morning-audit
description: "Run a 60-second daily cross-channel briefing covering spend pacing, ROAS, CPA anomalies, guardrails, and pixel health across connected ad accounts. Use when a user asks for a morning check-in, daily ad status, pacing check, or overnight spend summary."
---

# Morning Audit

Deliver a 60-second daily briefing across every connected ad channel so budget runaways, conversion drops, and tracking faults surface before noon. Reads only; this plugin never pauses campaigns or changes budgets.

## 1. Confirm workspace and accounts

Call `get_connection_status` and `list_connected_accounts`. List the active **Platform**, **Account Name**, and **Account ID** before pulling numbers.

No ad account connected yet? Paste a CSV export or ad-manager screenshot for an instant audit (see **csv-screenshot-ad-audit**), drop a website URL for a 20-second public scan (`get_public_ad_library`, `audit_llm_crawler_readiness`, `research_campaign_opportunity`), or open a 1-click OAuth link via `get_connect_link`.

## 2. Pull yesterday against a 7-day baseline

Start with the unified rollups and daily pacing views:

- **Cross-channel rollups:** `get_paid_media_report`, `get_account_spend_summary`, `get_daily_spend`, and `audit_campaign_waste`.
- **Platform breakdowns (where connected):** `pull_google_ads_performance`, `pull_meta_ads_performance`, `pull_tiktok_ads_performance`, `pull_linkedin_ads_performance`, `pull_microsoft_ads_performance`, `pull_reddit_ads_performance`, `pull_x_ads_performance`, `pull_amazon_ads_performance`, and `list_campaigns`.
- **Changes, guardrails, and tracking:** `get_account_changelog`, `list_campaign_guardrails`, `get_pixel_health`, `get_spend_reconciliation`, `ga4_get_properties` + `ga4_get_report`, and `shopify_get_sales_summary` (for e-commerce stores). State plainly when a source is disconnected or unverified rather than filling gaps with zeros.

## 3. Flag what needs attention today

Rank overnight signals by dollar impact:

- **Pacing and spend spikes:** Yesterday's spend from `get_daily_spend` more than 25% above or below the 7-day daily average, or monthly run rate drifting off guardrails (`list_campaign_guardrails`).
- **Conversion and tracking cliffs:** Sharp drop in conversions while clicks stay steady. Check `get_account_changelog`, `get_pixel_health`, and `ga4_get_report` before blaming campaign performance.
- **Efficiency drift:** Blended or per-channel CPA, ROAS, or Shopify MER moving outside its 7-day range.
- **Zero-conversion spend:** Active campaigns flagged by `audit_campaign_waste` burning budget with zero recorded conversions over the lookback window.

## 4. Deliver the 60-second brief

Lead with the headline verdict in one sentence, followed by:

1. **Account summary table:** Platform, Account Name, Account ID, Yesterday Spend, 7-Day Daily Avg, Conversions, CPA or ROAS, and Status (`On Track`, `Watch`, `Action Needed`).
2. **Top 3 priorities today:** Specific campaigns and dollar impact, pointing to deeper skills (**wasted-spend-audit**, **ads-drop-root-cause**, **budget-pacing-monitor**, **pixel-capi-auditor**, or **kill-or-scale**).
3. **Recommended next steps:** Concrete adjustments for the account owner to apply in the ad platform UI or in the full Synter product at https://synterai.com.

## Rules

- Always state the exact date window and separate yesterday from the 7-day baseline.
- Never present missing tracking evidence as healthy; label empty `get_pixel_health` results as unverified.
- Label any demonstration or sample dataset clearly as sample data.
- Keep the brief concise enough to scan in 60 seconds.
