---
name: offline-conversion-audit
description: "Audit CRM deal-to-ad-click attribution and offline conversion readiness across HubSpot, Salesforce, Attio, GA4, and paid ad platforms. Strictly company and deal records only; zero personal contact exports. Use when ad platforms report leads while CRM pipeline lags."
---

# Offline Conversion & CRM Attribution Audit

Diagnose the gap between ad-platform "leads" and real CRM pipeline by comparing paid campaign spend against CRM company and deal outcomes (HubSpot, Salesforce, Attio). Strictly company-level and deal-level reads only; this plugin never exports personal contacts, sends outreach, or uploads offline conversion files.

## 1. Confirm connected ad platforms and CRM

Call `list_connected_accounts` and confirm **Platform**, **Account Name**, and **Account ID** for connected ad accounts and CRMs. Note plainly which CRMs are connected vs disconnected; offer `get_connect_link` when missing.

No CRM connected yet? Paste a company-and-deal pipeline summary CSV (without personal contact info) alongside your ad spend export for an instant lead-to-pipeline gap audit (see **csv-screenshot-ad-audit**).

## 2. Pull paid lead volume and CRM company/deal truth

Use a B2B-appropriate 30-to-90-day window so pipeline lag is respected:

- **Paid lead and spend data:** `get_paid_media_report`, `pull_google_ads_performance`, `pull_linkedin_ads_performance`, `pull_meta_ads_performance`, `pull_microsoft_ads_performance`, and `pull_reddit_ads_performance`.
- **CRM companies and deals (never personal contacts):** `get_crm_companies` and `get_crm_deals`, or provider-specific `hubspot_get_companies` + `hubspot_get_deals`, `salesforce_get_companies` + `salesforce_get_deals`, and `attio_get_companies` + `attio_get_deals`.
- **Attribution and tracking readiness:** `get_attribution`, `get_pixel_health`, `ga4_get_properties`, `ga4_get_conversions`, `ga4_get_report`, and `get_spend_reconciliation`.

## 3. Measure the lead-to-pipeline disconnect

Compare platform-reported conversions against real CRM deal progression:

- **Vanity lead inflation:** Campaigns generating cheap form fills or native lead-gen submits that produce zero qualified CRM deals.
- **Unattributed deal leakage:** Closed or open CRM deals missing `utm_source`, `utm_medium`, or `utm_campaign` source tags (or lacking click-ID persistence through multi-session B2B journeys).
- **Offline feedback gap:** Platforms bidding blindly on top-of-funnel form submits because qualified opportunity and closed-won stages are not fed back via Offline Conversion Imports or server CAPI.
- **Channel pipeline economics:** Cost per Open Deal, Cost per Qualified Pipeline Dollar, and Spend-to-Closed-Won ratio by channel (explicitly stating lag and match assumptions).

## 4. Deliver the offline attribution audit

Present:

1. **Channel lead-to-pipeline table:** Platform, Account ID, Period Spend, Platform Leads, Attributed Open Deals, Influenced Pipeline Value, Cost per Open Deal, and Attribution Coverage %.
2. **Root gaps:** Top 3 tracking or CRM stage-mapping leaks breaking offline feedback loops.
3. **Read-only implementation plan:** Recommended CRM stage milestones to feed back (for example, SQL and Closed-Won), UTM persistence checks (**utm-builder**), and server-side offline sync setup for the owner to configure in the ad platform UI or in the full Synter product at https://synterai.com.

## Rules

- Restrict all CRM inspection strictly to company and deal records; never extract or request personal contact lists.
- Never fabricate deal values or attribution percentages when CRM fields or UTM tags are missing; mark them unverified.
- Keep all recommendations strictly read-only.
