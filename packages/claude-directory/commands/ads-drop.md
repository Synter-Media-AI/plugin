---
name: ads-drop
description: "Diagnose why conversions, ROAS, leads, or impressions suddenly dropped using changelogs, daily spend, pixel health, and guardrails."
argument-hint: "[optional platform or drop-date]"
---

Run a read-only 5-layer root-cause triage for a sudden ad performance drop (following the **ads-drop-root-cause** skill).

1. Confirm accounts with `list_connected_accounts` and establish the exact drop window vs clean pre-drop baseline. If no accounts are connected, triage any pasted daily CSV or screenshot (**csv-screenshot-ad-audit**) or share `get_connect_link`.
2. Check mechanical faults before blaming creative:
   - Layer 1 (Edits & caps): `get_account_changelog`, `list_campaign_guardrails`, `list_autonomous_schedules`, `list_campaigns`.
   - Layer 2 (Tracking): `get_pixel_health`, `ga4_get_conversions`, `ga4_get_report`, `shopify_get_sales_summary`.
   - Layer 3 (Delivery & auction): `get_daily_spend`, `get_paid_media_report`, `shopify_get_inventory_status`, and connected channel pulls.
   - Layer 4 (Query & structure): `audit_account_structure`, `audit_campaign_waste`, `run_gaql_query`, `microsoft_ads_get_search_terms`.
   - Layer 5 (Page & creative): `get_product_analytics`, `get_ad_readback`.
3. Deliver the primary supported root cause, explicitly ruled-out layers, a before-vs-after metrics table with Account IDs, and concrete read-only recovery steps.
