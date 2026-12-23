---
name: x-reddit-social-ads-report
description: "Report and compare paid social performance beyond Meta across X Ads, Reddit Ads, Pinterest Ads, Snapchat Ads, and Spotify Ads with GA4 and attribution reconciliation. Use when a user asks how X, Reddit, Pinterest, Snap, or Spotify campaigns compare on CPA and ROAS."
---

# X, Reddit & Emerging Social Ads Report

Measure and benchmark paid social channels beyond Meta (X, Reddit, Pinterest, Snapchat, and Spotify) on real verified outcomes rather than platform vanity clicks. Reads only; targeting, creative, and budget edits happen in each ad manager or the full Synter product at https://synterai.com.

## 1. Confirm connected social accounts

Call `list_connected_accounts` and confirm **Platform**, **Account Name**, and **Account ID** across X Ads, Reddit Ads, Pinterest Ads, Snapchat Ads, and Spotify Ads. Note plainly which channels are disconnected and offer `get_connect_link` when needed.

No account connected yet? Paste a Reddit, X, Pinterest, or Snap CSV export or screenshot for an instant efficiency audit (see **csv-screenshot-ad-audit**).

## 2. Pull performance and analytics ground truth

Pull matching 7-day and 30-day windows across every connected channel:

- **Paid social performance:** `pull_x_ads_performance`, `pull_reddit_ads_performance`, `pull_pinterest_ads_performance`, `pull_snap_ads_performance`, and `pull_spotify_ads_performance`.
- **Cross-channel context:** `get_paid_media_report`, `get_account_spend_summary`, `audit_campaign_waste`, and `list_campaigns` to benchmark emerging social against Google, Meta, and LinkedIn.
- **Click quality and conversion truth:** `ga4_get_properties`, `ga4_get_report` (comparing click-to-session ratio and conversion rate by `utm_source` / `utm_medium` / `paid_social`), `get_attribution`, `get_pixel_health` (verifying `rdt_cid` and pixel/CAPI signals), and `get_spend_reconciliation`.

## 3. Diagnose channel-specific failure modes

Evaluate each channel against its real auction behavior:

- **Reddit Ads:** Check subreddit and interest alignment plus click-to-session drop-off in GA4; broad targeting often drives cheap low-intent clicks that burn budget without conversions.
- **X Ads:** Separate link-click campaigns from conversion-tracked campaigns; verify GA4 engagement rate so accidental timeline taps do not disguise weak downstream conversion.
- **Pinterest and Snapchat:** Check creative freshness, mobile landing-page speed, and view-through vs click-through conversion gaps.
- **Spotify Audio:** Judge primarily on reach, CPM, completion rate, and assisted or branded search lift (`get_attribution`, `ga4_get_report`) rather than last-click clicks alone.

## 4. Deliver the multi-social comparison

Output:

1. **Channel comparison table:** Platform, Account Name, Account ID, Spend, Impressions, Clicks, CTR, CPC, GA4 Sessions, Click-to-Session %, Platform Conversions, GA4 Conversions, and Verified CPA.
2. **Keep, Fix, or Cut verdicts** per channel using minimum-data gates (see **kill-or-scale**).
3. **Read-only next steps** for targeting, creative, or UTM cleanup (`utm-builder`) to apply in each ad platform UI or in the full Synter product at https://synterai.com.

## Rules

- Always compare platform clicks against GA4 landing sessions when GA4 is connected to expose click-quality gaps.
- Report missing pixel or CAPI evidence as unverified rather than claiming tracking works.
- Keep all recommendations read-only.
