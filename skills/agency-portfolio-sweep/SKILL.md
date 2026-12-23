---
name: agency-portfolio-sweep
description: "Run a multi-workspace and multi-account agency portfolio triage covering spend pacing, wasted spend, guardrails, and tracking anomalies across every accessible client workspace. Use when an agency or growth lead asks to check all client accounts at once."
---

# Agency Portfolio Sweep

Triage every connected ad account and accessible workspace in one morning pass so agencies and multi-brand operators spot red accounts in minutes instead of opening ten ad managers. Reads only; client account edits happen in platform UIs or the full Synter product at https://synterai.com.

## 1. Enumerate accessible workspaces and connected accounts

Call `get_workspaces`, `get_connection_status`, `list_connected_accounts`, and `verify_platform_accounts`.

List every authorized workspace ID, client/advertiser name, platform, account name, and account ID. Never cross-contaminate one client's numbers or brand context into another client's section.

No accounts connected yet? Paste a multi-client summary CSV export for an instant red/amber/green triage (see **csv-screenshot-ad-audit**), or share `get_connect_link` to onboard an account.

## 2. Run the portfolio health sweep

For the active workspace (and each authorized account returned by the tools), pull:

- **Spend and waste triage:** `get_account_spend_summary`, `get_daily_spend`, `get_paid_media_report`, and `audit_campaign_waste`.
- **Guardrails, schedules, and recent changes:** `list_campaign_guardrails`, `list_autonomous_schedules`, `get_account_changelog`, and `get_pending_approvals`.
- **Tracking and billing integrity:** `get_pixel_health` and `get_spend_reconciliation`.

Note plainly if switching workspaces requires user action in the client settings; never assume data from workspaces not returned by the tools.

## 3. Score every account Red, Amber, or Green

Rank accounts strictly by urgency and budget at risk:

- **Red (Immediate Action):** Spend runaway (>30% above 7-day pace), zero conversions on meaningful spend with broken pixel signals, disapproved or halted top campaigns, or guardrail breach.
- **Amber (Review Today):** Pacing drift of 15% to 30%, climbing CPA over 7 days, elevated waste share in `audit_campaign_waste`, or unverified tracking on a scaling account.
- **Green (Healthy):** Spend on pace, CPA/ROAS within target band, tracking verified, no unexplained changelog shocks.

## 4. Deliver the agency triage board

Present:

1. **Portfolio triage table (Red -> Amber -> Green):** Workspace, Platform, Account Name, Account ID, 7-Day Spend, Daily Pace Status, Observed Waste $, Tracking Status, Health Badge, and Top Issue.
2. **Client-by-client priority queue:** Top 1 to 2 read-only actions for each Red and Amber account, with suggested follow-up skills (**wasted-spend-audit**, **ads-drop-root-cause**, **budget-pacing-monitor**, or **pixel-capi-auditor**).
3. **Owner execution note:** All live changes are applied by the account team in each ad platform UI or in the full Synter product at https://synterai.com.

## Rules

- Maintain strict tenant isolation: label every metric with its exact Workspace, Platform, Account Name, and Account ID.
- Never claim access to workspaces or accounts that `get_workspaces` and `list_connected_accounts` did not return.
- Report unverified tracking or missing spend data plainly rather than marking an account Green.
