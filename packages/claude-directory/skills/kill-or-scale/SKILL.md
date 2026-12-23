---
name: kill-or-scale
description: "Apply a statistical minimum-data decision framework to classify active campaigns into Kill, Fix, Hold, or Scale recommendations without touching live budgets. Use when a user asks which campaigns to pause, which winners to scale, or how to reallocate ad spend safely."
---

# Kill or Scale Decision Framework

Separate real winners and real bleeders from early statistical noise before moving budget. Reads only; this skill produces a defendable decision matrix for the account owner to apply in the platform UI or execute in the full Synter product at https://synterai.com.

## 1. Confirm accounts, targets, and window

Call `list_connected_accounts` and confirm **Platform**, **Account Name**, and **Account ID**.

Ask for the target CPA or target ROAS (and gross margin if judging ROAS) whenever the user has not provided one. Never invent a target or margin. Pick a stable evaluation window (14 to 30 days) and account for conversion lag before judging recent days.

## 2. Gather verified performance

Pull campaign-level results across connected channels using `list_campaigns`, `pull_google_ads_performance`, `pull_meta_ads_performance`, `pull_linkedin_ads_performance`, `pull_microsoft_ads_performance`, and `pull_reddit_ads_performance`.

Reconcile platform claims against `ga4_get_report`, `get_attribution`, and `measure_incrementality` where available. Verify tracking is not broken (`get_pixel_health`) before marking any campaign for a pause. Use `forecast_campaign` to check incremental volume headroom on scale candidates.

## 3. Apply minimum-data decision gates

Classify every active campaign strictly by evidence:

- **Hold (Insufficient Data):** Spend is below 2x target CPA, click volume is under 100 clicks on Search (or under 1,000 impressions on Paid Social), or the campaign has been running fewer than 7 days. Do not recommend killing or scaling noise.
- **Kill (Recommend Pause or Cut):** Spend exceeds 2.5x to 3x target CPA with zero conversions, or sustained CPA sits more than 50% worse than target across 14+ days with healthy tracking and no clear landing-page or query fix.
- **Fix First (Diagnose Before Cutting):** High CTR paired with weak conversion rate points to landing-page or offer friction (see **landing-page-cro-audit**); healthy conversion rate paired with high CPC points to query or match-type bleed (see **wasted-spend-audit**).
- **Scale (Recommend Controlled 20% Steps):** At or better than target CPA or ROAS across 14+ days with repeatable conversion volume, stable frequency, and forecast headroom. Recommend raising budgets in 15% to 25% increments rather than doubling overnight to protect auction pacing.

## 4. Present the decision matrix

Deliver a structured table showing:

- **Platform, Account Name, Account ID, Campaign Name and ID**
- **Window Spend, Clicks, Conversions, CPA or ROAS vs Target**
- **Verdict (`Kill`, `Fix First`, `Hold`, `Scale`)**
- **Evidence Basis:** Exact sample size, attribution source, and conversion-lag caveat.
- **Suggested Reallocation:** Dollar amount to trim from Kill campaigns and shift into Scale winners for the owner to apply in the ad platform UI or in the full Synter product at https://synterai.com.

## Rules

- Never recommend pausing a campaign on a single bad day or without passing the minimum-data gate.
- State conversion lag and attribution windows explicitly so long sales cycles are not cut prematurely.
- Keep all recommendations read-only; never claim budgets or campaign statuses were changed.
