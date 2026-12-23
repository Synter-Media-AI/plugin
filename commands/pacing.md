---
name: pacing
description: "Check month-to-date ad spend pacing against monthly budget targets, daily run rates, and campaign guardrails."
argument-hint: "[optional monthly-budget]"
---

Run a read-only budget pacing check across connected ad accounts (following the **budget-pacing-monitor** skill).

1. Confirm accounts with `list_connected_accounts` and confirm monthly or flight budget targets (ask if not supplied; never invent a target). If no accounts are connected, calculate pacing from any pasted spend table (**csv-screenshot-ad-audit**) or share `get_connect_link`.
2. Pull `get_daily_spend`, `get_account_spend_summary`, `get_paid_media_report`, `list_campaign_guardrails`, `list_autonomous_schedules`, `get_account_changelog`, and `get_spend_reconciliation`.
3. Output Expected Pacing %, Actual MTD Pacing %, Projected Month-End Spend, Required Daily Run Rate, and any over-pacing (>110%), under-pacing (<85%), or single-day spend spike flags. Keep all budget adjustment recommendations read-only for the owner to apply in platform UIs or at https://synterai.com.
