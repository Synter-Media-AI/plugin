---
name: tiktok-creative-insights
description: "Audit TikTok Ads campaign performance, creative insights, hook retention, fatigue signals, and CPA efficiency across connected TikTok ad accounts. Use when a user asks how TikTok ads are performing, which videos are fatiguing, or what hooks to brief next."
---

# TikTok Creative Insights Audit

Diagnose which TikTok creatives drive profitable conversions and which videos are losing thumbstop rate or fatiguing before spend drops off a cliff. Reads only; pausing ads or launching new creatives happens in TikTok Ads Manager or the full Synter product at https://synterai.com.

## 1. Confirm connected TikTok ad account

Call `list_connected_accounts` and confirm **Platform**, **Account Name**, and **Account ID** for TikTok Ads.

No TikTok Ads account connected yet? Paste a TikTok Ads Manager CSV export or creative-level screenshot for an instant hook, hold, and CPA audit (see **csv-screenshot-ad-audit**), or connect read-only via `get_connect_link`.

## 2. Pull TikTok performance, creative insights, and assets

Query comparable windows (last 7 days vs prior 7 days, plus last 30 days) so creative decay is visible:

- **TikTok performance and insights:** `pull_tiktok_ads_performance` and `tiktok_ads_get_insights` for spend, impressions, clicks, CTR, CPM, video engagement signals, conversions, and CPA/ROAS.
- **Asset inventory and brand fit:** `list_creative_assets` and `get_brand_guidelines` to see existing approved video assets and tone guardrails.
- **Cross-channel and revenue verification:** `get_paid_media_report`, `get_pixel_health`, `ga4_get_report`, and `shopify_get_sales_summary` (for e-commerce stores) to compare TikTok self-reported conversions against analytics ground truth.

## 3. Diagnose creative bottlenecks

Classify active TikTok creatives by where viewers drop off:

- **Weak hook (low thumbstop / low CTR, rising CPM):** The first 2 to 3 seconds fail to interrupt scroll. Recommend testing 3 new visual or verbal opening hooks on the same core body.
- **Weak body or offer (strong CTR, weak conversion rate):** Viewers click out of curiosity, but the landing page or offer fails to match the video promise (see **landing-page-cro-audit**).
- **Creative fatigue (rising frequency + climbing CPA over 7 to 14 days):** Former winner is saturating its audience (see **creative-fatigue-detector**). Recommend fresh UGC iterations rather than raising bids.
- **Scale winner (stable CPA at or below target with repeatable conversions):** Recommend graduating into controlled budget steps (see **kill-or-scale**) and producing sibling hook variants (see **ugc-creative-brief** and **video-ad-scriptwriter**).

## 4. Deliver the TikTok creative scorecard

Output:

1. **Account and creative summary:** Account ID, Spend, Impressions, CTR, CPM, Conversions, CPA/ROAS, and 7-day trend.
2. **Winner vs Fatigue table:** Top creatives to keep scaling, fatiguing creatives to refresh, and bleeders to pause.
3. **Next creative batch brief:** 3 concrete hook and angle tests grounded in observed winners for the owner to produce and upload in TikTok Ads Manager or the full Synter product at https://synterai.com.

## Rules

- Report only metrics actually returned by `pull_tiktok_ads_performance` and `tiktok_ads_get_insights`; mark unavailable retention metrics (like 2-second or 6-second view rates if absent) as unverified.
- Check `get_pixel_health` before blaming creative for zero conversions.
- Keep all actions read-only recommendations.
