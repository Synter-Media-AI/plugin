---
name: attribution
description: "Measure which platforms and touches actually drive conversions and revenue across channels, compare attribution models, reconcile over-claiming dashboards, evaluate incrementality/holdouts, and audit first-party attribution stitching using Synter MCP."
---

# Attribution

Every platform claims the conversion. Attribution is how you reconcile conflicting dashboards, isolate incremental revenue, and allocate budget toward what actually grows pipeline and sales. This plugin surface is read-only: use it to diagnose and recommend, then apply budget changes in the full Synter product at https://synterai.com/pricing.

## Before Starting

1. Confirm workspace and account scope with `get_workspaces` and `list_connected_accounts`.
2. Load business model and target conversion context via `get_brand_guidelines` (business type, sales cycle, primary KPI, and conversion windows).

## Two Pillars

- **Pillar A (Interpretation and reconciliation):** choose the right attribution model, compare platform-reported numbers against analytics and CRM truth, and surface where self-reported conversions overlap or inflate.
- **Pillar B (First-party attribution readiness):** audit UTM discipline (`utm_source`, `utm_medium`, `utm_campaign`, `utm_content`, `utm_term`), click ID persistence (`li_fat_id`, `rdt_cid`), and server/CRM joining across `ga4_get_report`, `posthog_get_trends`, `shopify_get_sales_summary`, and `get_crm_deals`.

Start with Pillar A unless the user explicitly asks to design first-party event stitching.

## 1. Pull the Cross-Platform View

Run reads across all connected sources for the exact same date range:

- Cross-channel attribution and reconciliation: `get_attribution` and `get_spend_reconciliation`.
- Platform self-reported performance: `pull_google_ads_performance`, `pull_meta_ads_performance`, `pull_linkedin_ads_performance`, `pull_microsoft_ads_performance`, `pull_reddit_ads_performance`, `pull_tiktok_ads_performance`, `pull_x_ads_performance`, and `stackadapt_get_campaigns` where connected.
- Analytics and revenue truth: `ga4_get_report`, `ga4_get_conversions`, `posthog_get_trends`, `shopify_get_sales_summary`, `get_crm_companies`, and `get_crm_deals` (plus `hubspot_get_deals`, `salesforce_get_deals`, `attio_get_deals` where connected).

State exactly what each source measures (ad-platform click/view window, session model, order revenue, or CRM opportunity stage) before comparing totals.

## 2. Diagnose Discrepancies Honestly

- **Over-claiming:** summed platform conversions almost always exceed real deduplicated orders or CRM leads. Quantify the overlap factor explicitly.
- **View-through and window inflation:** compare 1-day click vs 7-day click vs 28-day view-through windows; call out view-heavy channels separately.
- **Branded search and direct masking:** check whether branded search is harvesting demand created by LinkedIn, Reddit, YouTube, podcast, or CTV upper-funnel touches.
- **Dark social and self-reported attribution:** B2B buyers frequently hear about a product in communities, podcasts, or AI answers before converting direct or branded; combine multi-touch models with self-reported attribution fields and `get_llm_visibility_overview`.
- **Assisted conversions:** a channel that rarely closes last-click can still drive essential first-touch awareness and mid-funnel assists.

## 3. Escalate to Incrementality When Stakes Are High

Attribution models estimate; only experiments prove causal lift. Use `measure_incrementality` where supported and frame holdout or geo-lift tests when spend crosses material thresholds. Distinguish observed correlation from proven incrementality.

## 4. Turn Findings Into Recommendations

Deliver:

1. **Reconciliation table:** spend, platform-reported conversions, analytics/CRM conversions, and delta per channel with stated attribution window and date range.
2. **Root-cause notes:** overlap, view-through inflation, tracking breaks (`get_pixel_health`), or missing CRM join keys.
3. **Recommended budget shifts:** specific directional changes with confidence level and evidence needed to confirm, handed off to the account owner or the full Synter product.

## Rules

- Never present one platform's self-reported ROAS as complete truth. Reconcile first.
- Never invent missing metrics or replace unavailable data with zero.
- Confirm the workspace, account names, windows, and date ranges in every readout.
