---
name: snapchat-ads-mcp
description: "Manages Snapchat Ads campaigns, cascading ad squad statuses, 9:16 media uploads, creatives, Snap Pixels, test events, and performance reports. Use when the user asks to create, pause, or enable Snapchat campaigns, build isolated ad squads, upload vertical ad media, verify Snap Pixels, or pull Snapchat reports; do not use for organic Snapchat Story posting."
---

# Snapchat Ads MCP

Create, manage, verify, and optimize Snapchat Ads (`campaign -> ad squad -> ad`) via `run ppc script` (`platform: "SNAPCHAT"`). Nango automatically injects `SNAPCHAT_ACCESS_TOKEN` and the selected `SNAPCHAT_AD_ACCOUNT_ID`.

## Inputs & Prerequisites

1. **Connected Snapchat Ad Account**: Selected `SNAPCHAT_AD_ACCOUNT_ID` in workspace Connections.
2. **Snap Pixel Readiness (Mandatory for Conversion Bidding)**: Goals such as `PIXEL_PURCHASE` require an active pixel ID verified via `snap ads list pixels` (or created via `snap ads create pixel` + verified with `snap ads test event`).
3. **2026 Creative & Synthetic-Media Specs**:
   - **Video**: `9:16` (`1080x1920`), `3-6s` sweet spot (first 6s non-skip), `MP4`/`MOV` (`H.264`, `<=1 GB`), **sound-on** native pacing.
   - **Synthetic Media Gate**: Run `synthetic-media-disclosure` before shipping any AI-generated visual or cloned voice, and embed C2PA content credentials (NY synthetic-performer law effective Jun 9, 2026 + deceptive-ad rules).

## Supported Scripts & Objective Mapping

| Workflow Stage | Certified Scripts |
|---|---|
| **Campaigns** | `snap ads list campaigns`, `snap ads create campaign`, `snap ads update campaign`, `snap ads pause campaign` |
| **Ad Squads** | `snap ads create adsquad`, `snap ads list adsquads` |
| **Media & Creatives** | `snap ads upload media`, `snap ads create creative`, `snap ads create ad`, `snap ads list ads` |
| **Pixels & Measurement** | `snap ads create pixel`, `snap ads list pixels`, `snap ads test event` |
| **Reporting** | `snap ads get report` |

- **Canonical Objectives**: `WEB_CONVERSION` (traffic & web conversions), `BRAND_AWARENESS`, `VIDEO_VIEW`, `LEAD_GENERATION`, `CATALOG_SALES`, `ENGAGEMENT`.

## Execution & Optimization Workflow

1. **Audit Baseline Performance & Pixel Health**
   Pull `snap ads get report --days 30 --level campaign` and `snap ads list adsquads`, reviewing spend, swipes, swipe-up rate (`<0.40%` triggers eCPM penalties), 2s view rate, screen time (`<1.5s` instant skips starve delivery), and pixel events (`snap ads list pixels`).

2. **Stage Campaign, Isolated Ad Squads & 9:16 Creatives (`PAUSED`)**
   - Default new builds to `--status PAUSED` and automatic `placement v2` unless explicit placement restrictions are requested:
     ```json
     {
       "script name": "snap ads create campaign",
       "platform": "SNAPCHAT",
       "args": ["--name", "Q2 Web Conversions", "--objective", "WEB_CONVERSION", "--daily-budget", "100", "--status", "PAUSED"]
     }
     ```
     *(Snapchat's raw API uses micro-currency, while certified Synter scripts accept dollar amounts where documented.)*
   - **Mandatory eCPM Quality & Competitor Isolation**:
     $$\text{eCPM} = \text{Bid} \times \text{eSwipe / eCVR} \times \text{Quality Factor (Screen Time, 2s View Rate, Positive vs. Skip Actions)}$$
     NEVER blend multiple competitor lifestyle categories, lookalikes, or competitor custom audiences in one ad squad. Create dedicated `AdSquad_Competitor_[Brand]` squads with tight age/geo filters and tailored 3-6s `9:16` hooks.
   - Upload media via `snap ads upload media`, assemble `snap ads create creative`, and attach via `snap ads create ad`.

3. **Obtain Approval & Cascade Enable/Pause Across Child Ad Squads**
   - **CRITICAL Cascade Rule**: Snapchat ad squads default to `PAUSED` - flipping a campaign `ACTIVE` alone will **not** serve while child ad squads stay `PAUSED`. Use `snap ads update campaign` with `--cascade` (passed automatically by Web Agent enable/pause routing) or `snap ads pause campaign --action pause|enable` after explicit user sign-off.
   - Always use certified Synter update scripts (`snap ads update campaign --daily-budget ...`), which fetch-and-merge full entity objects before `PUT` (raw partial `PUT` payloads wipe unspecified Snapchat fields).

4. **Re-Pull Child Ad Squad Status Post-Write**
   Re-run `snap ads list adsquads` and `snap ads list ads` after enabling to verify children transitioned out of `PAUSED` - never rely on campaign-level status alone.

## Safety & Irreversible Delete Gate

- **Destructive Cleanup Warning (`--action delete` / `--action archive`)**: Snapchat implements cleanup as an irreversible **DELETE** rather than a revivable archive. Never pass `--action archive` or `--action delete` to `snap ads pause campaign` unless the user explicitly asks to permanently remove the campaign; use `--action pause` for reversible stops.

## Error Recovery & Fallback

| Symptom / Error | Cause | Resolution |
|---|---|---|
| Campaign `ACTIVE` with `0` impressions | Child ad squads still `PAUSED` or swipe rate `<0.40%` | Run `snap ads list adsquads`; cascade enable to child squads or refresh the first-2-second `9:16` hook. |
| `PIXEL_PURCHASE` rejected on ad squad | Missing or unverified Snap Pixel | Verify pixel ID via `snap ads list pixels` and fire `snap ads test event` before attaching conversion goal. |
| Partial `PUT` field loss error | Raw API call omitted full Snapchat entity | Route all edits strictly through `snap ads update campaign` (fetch-merge-PUT). |

## Output Example

```markdown
### Snapchat Campaign Staged - Account `SNAPCHAT_AD_ACCOUNT_ID`
- **Campaign**: `Q2 Web Conversions` (`WEB_CONVERSION`, `$100/day`, `PAUSED`)
- **Ad Squad**: `AdSquad_Core_US_25_44` (`placement v2`, `PIXEL_PURCHASE` verified)
- **Creative**: `9:16` (`1080x1920`, `5.2s`, C2PA credentials embedded)
- **Next Step**: Reply to approve `--cascade` activation across campaign and child ad squad.
```
---

> **Read-only plugin scope:** This listing runs read-only reporting and audit tools over Synter's `/mcp/directory` endpoint. Any recommended campaign, budget, creative, or audience changes are advisory only and must be reviewed and applied inside the ad platform UI or Synter (`https://synterai.com`).
