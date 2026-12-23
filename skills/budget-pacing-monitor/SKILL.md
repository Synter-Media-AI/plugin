---
name: budget-pacing-monitor
description: "Track month-to-date and flight ad spend pacing against monthly budget targets, campaign guardrails, and daily run rates across all connected ad platforms. Use when a user asks if spend is on pace, over-pacing, under-spending, or approaching budget caps."
---

# Budget Pacing Monitor

Catch under-spending and over-pacing early enough in the month to steer smoothly instead of scrambling on the 28th. Reads only; daily budget edits and guardrail changes happen in the ad platform UI or the full Synter product at https://synterai.com.

## 1. Confirm accounts, budget targets, and period

Call `list_connected_accounts` and confirm **Platform**, **Account Name**, and **Account ID**.

No account connected yet? Paste a month-to-date spend table or CSV export with your monthly budget target for an instant pacing forecast (see **csv-screenshot-ad-audit**), or connect via `get_connect_link`.

Ask for the target monthly or flight budget per channel if it is not stored in campaign guardrails. Never invent a target budget.

## 2. Pull daily spend, caps, and guardrails

Gather pacing evidence across connected accounts:

- **Spend velocity and rollups:** `get_daily_spend`, `get_account_spend_summary`, `get_paid_media_report`, and `get_spend_reconciliation`.
- **Active caps, guardrails, and schedules:** `list_campaign_guardrails`, `list_autonomous_schedules`, `list_campaigns`, and `get_account_changelog` (to spot recent manual budget jumps).
- **Channel detail (where needed):** `pull_google_ads_performance`, `pull_meta_ads_performance`, `pull_tiktok_ads_performance`, `pull_linkedin_ads_performance`, `pull_microsoft_ads_performance`, `pull_reddit_ads_performance`, and `pull_x_ads_performance`.

## 3. Calculate exact pacing status

Compute for the whole workspace and for each channel:

- **Expected Pacing %** = days elapsed in month divided by total days in month.
- **Actual Pacing %** = MTD spend divided by monthly target budget.
- **Projected Month-End Spend** = `MTD spend + (trailing 7-day average daily spend * remaining days)`.
- **Required Daily Run Rate** = `(monthly target - MTD spend) / remaining days`.

Flag three failure patterns:

- **Over-pacing (>110% projected):** Risk of exhausting budget early or tripping spend caps (`list_campaign_guardrails`).
- **Under-pacing (<85% projected):** Audience saturation, tight bid caps, disapproved ads, or paused ad groups leaving planned pipeline on the table.
- **Fat-finger daily budget jump:** Any sudden 3x to 20x single-day spend spike in `get_daily_spend` or `get_account_changelog`.

## 4. Deliver the pacing report

Output a channel-by-channel pacing table (Platform, Account Name, Account ID, Target Budget, MTD Spend, Expected %, Actual %, Projected Month-End, Variance $, Required Daily Spend, Status) plus specific daily-budget adjustments for the owner to apply in the platform UI or in the full Synter product at https://synterai.com.

## Rules

- Always separate observed MTD spend from trailing-average projections.
- Flag disconnected channels or unverified billing figures plainly instead of assuming zero spend.
- Keep all budget adjustments strictly read-only recommendations.
