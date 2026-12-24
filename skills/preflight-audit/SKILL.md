---
name: preflight-audit
description: "Run a read-only pre-launch readiness audit checking account verification, tracking/pixel health, spend guardrails, and staged campaign plans via Synter MCP before any live spend."
---

# Campaign Preflight Audit (Read-Only MCP)

Verify every safety, tracking, and account-integrity prerequisite before a campaign plan launches live spend. Read-only surface; plan approvals and live execution happen in each ad platform UI.

## Workflow

1. Confirm workspace and account identities with `list_connected_accounts` and `verify_platform_accounts`.
2. Inspect active workspace budget ceilings and safety rules using `list_campaign_guardrails`.
3. Verify tracking and conversion diagnostics via `get_pixel_health`, `ga4_get_properties`, and `ga4_get_conversions`.
4. Inspect the staged plan with `get_campaign_plan` and check `list_creative_assets` for verified creative references.
5. Run `run_launch_preflight` to surface automated readiness checks and blockers.

## Output Checklist

- Pass / Fail / Unverified status table for: Account Identity, Conversion Tracking, Pixel/CAPI Health, Budget Guardrails, Creative Assets, Targeting/Exclusions, and URL/UTM Parameters.
- Exact remediation steps for every Fail or Unverified item.
- Clear launch verdict: ready for operator launch in the ad platform UI, or hold until listed blockers clear.
