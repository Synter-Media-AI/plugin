---
name: growth-play-objectives
description: "Map growth-play template campaign types to exact platform --objective, --delivery-goal-group, and --channel CLI enums before launch. Use when activating growth plays or building X, Snapchat, Spotify, Pinterest, TikTok, Reddit, StackAdapt, Trade Desk, DV360, or Amazon DSP campaigns; do not use for Google, Meta, or LinkedIn objective selection."
---

# Growth Play -> Script Objective & Channel Mapping

Translate normalized growth-play `campaignType` templates into the exact `--objective`, `--delivery-goal-group`, or `--channel` enum accepted by each non-Google/Meta/LinkedIn creation script to prevent `"Invalid objective"` / `"Performance goal isn't available"` HTTP 400 rejections.

## Prerequisites & Verification Gate

1. **Identify target platform & template `campaignType`** (`awareness`, `traffic`, `conversions`, `lead generation`, `video views`, `engagement`, `catalog sales` / `shopping`, `app installs`, `audio`).
2. **Runtime contract check**: Whenever an enum looks ambiguous or a script was recently updated, call `inspect script` on the target creation script first to verify its live `--objective` / `--channel` `choices` before invoking `run ppc script`.

---

## Execution Workflow

### Step 1: Resolve Social Ad Platform Objective Flags

| Platform | `campaignType` -> Exact Flag & Enum | Creation Script |
|---|---|---|
| **X (Twitter)** | `engagement` -> `--objective ENGAGEMENTS`<br>`traffic` -> `--objective WEBSITE_CLICKS`<br>`conversions` -> `--objective WEBSITE_CONVERSIONS`<br>`awareness` -> `--objective AWARENESS`<br>`video views` -> `--objective VIDEO_VIEWS`<br>`app installs` -> `--objective APP_INSTALLS` | `x ads create line item` |
| **Snapchat** | `traffic` / `conversions` -> `--objective WEB_CONVERSION`<br>`awareness` -> `--objective BRAND_AWARENESS`<br>`video views` -> `--objective VIDEO_VIEW`<br>`lead generation` -> `--objective LEAD_GENERATION`<br>`catalog sales` -> `--objective CATALOG_SALES`<br>`engagement` -> `--objective ENGAGEMENT` | `snap ads create campaign` |
| **Spotify** | `audio` / `awareness` -> `--delivery-goal-group AWARENESS`<br>`traffic` / `website traffic` -> `--delivery-goal-group WEBSITE_TRAFFIC`<br>`lead generation` / `lead gen` -> `--delivery-goal-group LEAD_GEN`<br>`engagement` -> `--delivery-goal-group ENGAGEMENT_ON_SPOTIFY` | `spotify ads create campaign` |
| **Pinterest** | `traffic` -> `--objective CONSIDERATION`<br>`shopping` -> `--objective SALES --intended-promotion-type CATALOG`<br>`conversions` -> `--objective SALES`<br>`lead generation` -> `--objective LEADS`<br>`video views` -> `--objective VIDEO_COMPLETION`<br>`awareness` -> `--objective AWARENESS` | `pinterest ads create campaign` |
| **TikTok** | `traffic` -> `--objective TRAFFIC`<br>`conversions` -> `--objective WEB_CONVERSIONS`<br>`video views` -> `--objective VIDEO_VIEWS`<br>`lead generation` -> `--objective LEAD_GENERATION`<br>`catalog sales` -> `--objective PRODUCT_SALES` | `tiktok ads create campaign` |
| **Reddit** | `awareness` -> `--objective IMPRESSIONS` *(alias: `AWARENESS`)*<br>`traffic` -> `--objective CLICKS` *(alias: `TRAFFIC`)*<br>`conversions` -> `--objective CONVERSIONS`<br>`video views` -> `--objective VIDEO_VIEWABLE_IMPRESSIONS` *(alias: `VIDEO_VIEWS`)*<br>`lead generation` -> `--objective LEAD_GENERATION`<br>`catalog sales` -> `--objective CATALOG_SALES` | `reddit ads create campaign` |

### Step 2: Resolve Programmatic DSP `--channel` & Order Flags
Programmatic DSPs select inventory format via `--channel` (case-sensitive!) or product type rather than `--objective`:

| Platform | Accepted Values (Case-Sensitive) | Creation & Management Path |
|---|---|---|
| **StackAdapt** | `display`, `native`, `video`, `connected tv`, `audio` | Targeting via `stackadapt create audience` + `stackadapt upload audience`; build via native Campaign IDE tools `create stackadapt campaign` -> `create stackadapt creative` -> `create stackadapt ad` (load `stackadapt-ads-mcp`: structure before creative); manage via `stackadapt pause campaign` / `stackadapt update campaign budget` / `stackadapt pull metrics` |
| **The Trade Desk** | `Display`, `Native`, `Video`, `CTV`, `Audio` *(TitleCase)* | `trade desk create campaign` |
| **DV360** | `display`, `video`, `native`, `connected tv`, `audio` | Load `dv360-mcp` (`LINE_ITEM_TYPE_*` + `CAMPAIGN_GOAL_TYPE_*`) |
| **Amazon DSP** | `display`, `video`, `audio`, `streaming tv` | `amazon dsp create order` |

### Step 3: Stage Non-Serving Build & Confirm
Pass the mapped flag into the platform's paused/draft campaign creation workflow and obtain user approval before enabling live spend.

---

## Safety Gates & Error Recovery

- **Never guess casing or cross-platform enum names** (e.g., passing Meta's `OUTCOME_TRAFFIC` to Pinterest or lowercase `display` to The Trade Desk's `Display`).
- **400 `"Invalid objective"` / `"Performance goal isn't available"` recovery**: Stop immediately - do not blind-loop guesses. Call `inspect script` on the failing script, verify exact accepted enum choices and account eligibility, and update the staged call cleanly.

## Outputs & Example

Deliverable: Exact `(platform, tool/script, flag, enum value)` mapping verified against the table or `inspect script`.

**Example - Mapping a `"Website Conversions"` Growth Play Across Pinterest, Spotify, and Trade Desk:**
- **Pinterest**: `pinterest ads create campaign` -> `--objective SALES` (`LEADS` for signups)
- **Spotify** *(no direct web-conversion goal group)*: Flag mismatch -> map to `--delivery-goal-group WEBSITE_TRAFFIC` (`spotify ads create campaign`) after confirming with user.
- **The Trade Desk**: `trade desk create campaign` -> `--channel Display` (TitleCase verified via `inspect script`).
---

> **Read-only plugin scope:** This listing runs read-only reporting and audit tools over Synter's `/mcp/directory` endpoint. Any recommended campaign, budget, creative, or audience changes are advisory only and must be reviewed and applied inside the ad platform UI or Synter (`https://synterai.com`).
