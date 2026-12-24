---
name: taboola-ads-mcp
description: "Inspect Taboola Backstage accounts, list campaigns and items, pull breakdown reports, create paused native campaigns, and update budgets. Use when the user asks to check Taboola campaign delivery, pull site or country performance breakdowns, stage paused Taboola campaigns or items, or adjust CPC and spending caps; do not use for S2S conversion pixel setup or audience uploads."
---

# Taboola Ads MCP

Operate Taboola Backstage native advertising accounts via `run ppc script` with `"platform": "TABOOLA"`. Synter injects client credentials and mints the Backstage OAuth token server-side - never ask the user to paste secrets in chat.

## Prerequisites & Inputs

- **Workspace Connection:** Active `TABOOLA` connection in `/settings/credentials` (issued per advertiser by Taboola support or account management). If missing, direct the user to `/settings/credentials`.
- **Account Resolution (`--account-id`):** Alphabetic Taboola account slug. Defaults to the connected account; if using a network-level credential, run `taboola_get_accounts` first to select the exact sub-account.
- **Scope Boundaries:** Audience/segment uploads, conversion-rule creation, and bulk item edits are **not** exposed via these scripts (Taboola conversions flow through Synter's S2S pixel destination using click ID `tblci`).

## Step-by-Step Workflow

### 1. Discover Accounts, Campaigns & Items (Free Reads)
```json
{"script name":"taboola_get_accounts","platform":"TABOOLA","args":[]}
{"script name":"taboola_get_campaigns","platform":"TABOOLA","args":["--status","RUNNING"]}
{"script name":"taboola get campaign items","platform":"TABOOLA","args":["--campaign-id","12345"]}
```
`taboola_get_campaigns` paginates (`--page-size`, `--max-pages`, `--max-results`). If the response returns `partial` status, widen the flag named in `completeness.widen` before concluding a campaign is absent.

### 2. Pull Performance Breakdowns (Free Read)
```json
{"script name":"taboola_get_performance","platform":"TABOOLA","args":["--start-date","2026-09-01","--end-date","2026-09-23","--dimension","campaign day breakdown"]}
```
- **Supported `--dimension` values:** `day`, `week`, `month`, `campaign breakdown`, `campaign day breakdown`, `site breakdown`, `country breakdown`, `platform breakdown`.
- **Filters:** `--campaign-id`, `--platform DESK|PHON|TBLT`, `--country`.
- **Returned metrics:** `spent`, `clicks`, `impressions`, `visible impressions`, `ctr`, `cpc`, `cpm`, `cpa`, `conversions value`, `roas`.

### 3. Stage Paused Campaigns & Native Items (Dry-Run First, Approval Required)
1. **Preview with `--dry-run`:** Run every write script with `--dry-run` first and show the exact payload, budget rules, and target `--account-id` to the user.
2. **Create paused campaign (`taboola create campaign`):** Always created **paused** (`is active=false`).
   - Required: `--name`, `--branding-text`, `--marketing-objective` (`BRAND_AWARENESS | LEADS_GENERATION | ONLINE_PURCHASES | DRIVE_WEBSITE_TRAFFIC`).
   - Bidding & budget rules: `--bid-strategy` `MAX_CONVERSIONS` (default) or `TARGET_CPA` requires `--spending-limit` (unless `--spending-limit-model NONE`, in which case omit `--spending-limit`). `FIXED` or `SMART` also requires `--cpc`. Taboola enforces `--spending-limit > --cpc` and `--spending-limit >= 2 * --daily-cap`.
3. **Add campaign items (`taboola create campaign item`):** Pass `--campaign-id ID --url URL [--title --thumbnail-url --description]`. Taboola crawls the URL asynchronously (`CRAWLING`) before applying title/thumbnail overrides.
4. **Update status, caps, or CPC (`taboola update campaign`):** Pass `--campaign-id ID` with `--status ACTIVE|PAUSED`, `--daily-cap`, `--spending-limit`, `--spending-limit-model`, `--cpc`, `--name`, or `--end-date`.

## Safety & Approval Gates

- **Dry-Run + Explicit Approval:** Never execute `taboola create campaign`, `taboola create campaign item`, or `taboola update campaign` (except emergency `--status PAUSED` when requested) without showing the `--dry-run` preview and receiving user confirmation.
- **Launch Gate on `--status ACTIVE`:** Setting `--status ACTIVE` starts live spend and requires explicit launch approval; pausing (`--status PAUSED`) is never blocked.
- **Readback Verification:** Every write script reads back the mutated entity. If readback returns `unverified`, do **not** report the edit as complete.

## Error Recovery & Fallbacks

- **`partial` campaign inventory:** Increase `--max-pages` or `--max-results` per `completeness.widen` and re-query.
- **`CRAWLING` / `unverified` on item or campaign update:** Wait for Taboola URL crawl/propagation and verify with `taboola get campaign items` or `taboola_get_campaigns` before retrying; never duplicate items while `CRAWLING`.
- **Budget validation error (`spending-limit` vs `daily-cap` / `cpc`):** Adjust `--spending-limit` so it is strictly `> --cpc` and `>= 2× --daily-cap`, or omit `--spending-limit` when `--spending-limit-model NONE`.

## Output Contract & Concrete Example

Return: `--account-id`, `campaign id`, item IDs + crawl status, verified readback fields (`is active`, `daily cap`, `spending limit`, `cpc`), or breakdown table.

**Example - Stage a Paused Lead-Gen Native Campaign:**
1. Check sub-accounts via `taboola_get_accounts`.
2. Preview dry-run: `{"script name":"taboola create campaign","platform":"TABOOLA","args":["--name","Q4_B2B_Guide","--branding-text","Acme Cloud","--marketing-objective","LEADS_GENERATION","--bid-strategy","FIXED","--cpc","0.85","--daily-cap","100","--spending-limit","3000","--dry-run"]}`
3. After user approval, drop `--dry-run`, confirm `is active=false` on readback, then attach creative URLs via `taboola create campaign item`.
---

> **Read-only plugin scope:** This listing runs read-only reporting and audit tools over Synter's `/mcp/directory` endpoint. Any recommended campaign, budget, creative, or audience changes are advisory only and must be reviewed and applied inside the ad platform UI or Synter (`https://synterai.com`).
