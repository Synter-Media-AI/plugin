---
name: conversion-tracking
description: "Verify conversion actions, GA4 events, pixel/CAPI diagnostics, consent settings, UTM/click-ID continuity, and pre-launch tracking readiness across connected ad accounts using Synter MCP; hand off tag changes to the account owner."
---

# Conversion Tracking

A configured conversion action is not proof that the right event fires, deduplicates properly, or optimizes campaigns toward real revenue. Use this read-only skill to verify tracking health end-to-end before spending or scaling budget. Tag publishing and pixel edits happen in the tag manager or full Synter product at https://synterai.com/pricing.

## 1. Confirm Scope and Intended Conversion

1. Call `get_workspaces`, `list_connected_accounts`, and `verify_platform_accounts` to confirm exact workspace and ad account identities.
2. Call `get_brand_guidelines` to confirm the advertiser domain and primary conversion goal (qualified lead, booked demo, purchase, or subscription).
3. Inspect any staged campaign plan with `get_campaign_plan` to verify which conversion action campaigns intend to optimize toward.

## 2. Inspect Analytics and Pixel Diagnostics

Run read-only diagnostics in sequence:

- `ga4_get_properties`: select the exact production property (never mix staging and production).
- `ga4_get_conversions`: verify primary conversion events are marked accurately and distinguish primary revenue events from micro-conversions (page views, button clicks).
- `ga4_get_report`: confirm live event volume across the stated date window, checking for sudden zero-volume drops or inflated duplicate spikes.
- `get_pixel_health`: inspect available pixel and server-side signal diagnostics per connected ad platform.
- `posthog_get_event_definitions` and `posthog_get_trends`: cross-check product telemetry when connected.
- `shopify_get_sales_summary` or `get_crm_deals`: verify downstream order or qualified pipeline counts match firing conversion events.

## 3. Audit Signal Quality and Consent

Check every layer against observed evidence (marking unavailable checks as unverified rather than assuming pass):

- **Event deduplication:** browser pixel and server-side CAPI events must share a consistent `event_id` (and `order_id` / `transaction_id` for commerce) so purchases or leads are never double-counted.
- **Click-ID and UTM continuity:** confirm `utm_source`, `utm_medium`, `utm_campaign`, `utm_content`, `utm_term`, and platform click IDs (`li_fat_id`, `rdt_cid`) survive redirects and checkout/form handoffs.
- **Consent mode v2 signals:** verify `ad_storage`, `ad_user_data`, `ad_personalization`, and `analytics_storage` align with regional privacy requirements and are not silently zeroing valid conversions.
- **Primary vs secondary hygiene:** ensure low-intent events (scroll depth, PDF click, homepage view) are not set as primary bidding targets.
- **Customer exclusions:** note whether active customers should be excluded from acquisition bidding.

## 4. Report and Hand Off Fixes

Output a structured verification table covering:

- Workspace, account ID, property ID, and date range checked.
- Each conversion action, observed volume vs downstream CRM/commerce truth, and status (`pass`, `warning`, `broken`, or `unverified`).
- Exact root cause and step-by-step fix for the account owner in GTM, platform UI, or the full Synter product.
- Pre-launch hold recommendation: do not launch or scale spend until required primary conversion checks pass and a test event is confirmed after changes.
