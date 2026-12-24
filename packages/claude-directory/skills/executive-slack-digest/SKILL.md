---
name: executive-slack-digest
description: "Generate a copy-ready daily or weekly executive KPI digest formatted for Slack, leadership email, or founder standups covering blended spend, conversions, CPA, ROAS, pacing, and top 3 actions. Use when a user asks for a Slack summary, exec update, or leadership ad scorecard."
---

# Executive Slack & Leadership Digest

Turn raw multi-channel ad metrics into a crisp, zero-fluff leadership digest ready to paste straight into Slack, a Monday founder update, or an exec email. Reads only; this plugin never sends Slack messages, emails, or edits live campaigns.

## 1. Confirm accounts, period, and audience

Call `list_connected_accounts` and confirm **Platform**, **Account Name**, and **Account ID**.

No account connected yet? Paste a weekly ad summary CSV or dashboard screenshot and ask for a Slack-ready executive scorecard (see **csv-screenshot-ad-audit**), or connect read-only via `get_connect_link`.

Confirm the date range (default: yesterday or trailing 7 complete days vs prior 7 days) and target format (`Slack`, `Exec Email`, or `Board Slide Bullets`).

## 2. Pull reconciled KPIs and top signals

Gather verified numbers across connected platforms:

- **Cross-channel rollups and waste:** `get_paid_media_report`, `get_account_spend_summary`, `get_daily_spend`, and `audit_campaign_waste`.
- **Reconciliation and ground truth:** `get_spend_reconciliation`, `ga4_get_properties`, `ga4_get_report`, `shopify_get_sales_summary` (for e-commerce), `get_crm_deals` (for B2B pipeline context, deals only), `get_attribution`, and `get_pixel_health`.
- **Context on changes:** `get_account_changelog` and `list_campaign_guardrails`.

## 3. Format the copy-ready digest

Keep the output under 200 words for Slack (or 300 words for exec email), zero platform jargon, leading with the business result:

- **Headline line:** One declarative sentence covering total spend, verified conversions or revenue, blended CPA/ROAS/MER, and WoW delta.
- **Channel snapshot (compact block):** Top connected channels with Spend, Conversions, CPA or ROAS, and Pacing Status (`On Pace`, `Over`, `Under`).
- **What worked (1-2 bullets):** Real campaign or channel wins backed by verified numbers.
- **What needs attention (1-2 bullets):** Exact wasted spend (`audit_campaign_waste`), pacing drift, or tracking gaps (`get_pixel_health`).
- **Next 3 actions (owner-applied):** Concrete moves for the team to execute in ad platform UIs or the full Synter product at https://synterai.com.

## Rules

- Always list the exact date window and account scope (Platform, Account Name, Account ID) at the bottom as a footnote so numbers remain auditable.
- Distinguish platform-claimed revenue/conversions from GA4, Shopify, or CRM deal ground truth.
- Never claim the digest was posted to Slack or emailed; deliver clean copyable text in chat.
