---
name: amazon-ads-mcp
description: "Creates, audits, and optimizes Amazon Ads PPC across Sponsored Products, Brands, and Display campaigns, bids, and v3 reports. Use when managing Amazon Ads profiles, ASIN or keyword targets, portfolios, search-term harvesting, or Sponsored Products negative keywords (NEGATIVE_EXACT and NEGATIVE_PHRASE only)."
---

> **Script names below are illustrative.** Resolve the real name and its
> exact arguments with `list available scripts` and `inspect script` before
> calling - several examples in this file name scripts that are not in the
> public catalog.

# Amazon Ads MCP

Creates, audits, and optimizes Amazon Sponsored Products (SP), Sponsored Brands (SB), and Sponsored Display (SD) campaigns, ASIN/keyword targets, negative keywords, portfolios, and Reporting v3 analytics. For programmatic Streaming TV, OTT, or off-Amazon DSP orders, use `amazon-dsp-mcp` instead.

## Execution Modes & Bundled Resources

- **Synter Web Agent (Campaign IDE)**: Execute via `run ppc script` with `platform="AMAZON"` so Nango LWA tokens and regional scopes are injected server-side.
- **Standalone CLI / Amp MCP**: Uses the bundled local scripts cataloged in references/scripts-catalog.md (such as scripts/pull amazon ads.py, scripts/amazon ads list profiles.py, scripts/amazon ads create sp campaign.py, and scripts/amazon ads get reports.py).
- **API, Reporting v3 & Creative Specs**: See references/api-and-creative-specs.md.

## Approval card: send `summary` first on every write

The client shows the user a permission card built from the raw arguments. A
top-level string is one labeled row; each `args` element is one bullet. So on
every `execute` / `run tool` / `run action` write:

1. Send `summary` FIRST: one plain sentence with the action, platform,
   account, entity name, budget and bid with units, schedule, geo, audience,
   and whether it is draft, paused or live.
2. Write each flag and its value as ONE element, `--daily-budget=15`, so the
   card shows one line per setting. `--flag value` pairs still work.
3. The server derives the same sentence from the args (budget units from the
   script: cents, micros or dollars). If your summary states a different
   amount, account or ID, status or date, the call is refused with
   `SUMMARY_MISMATCH` and `canonical summary`; nothing runs. Fix the args, or
   re-send with the canonical sentence. Successful writes return
   `approval summary`.

```
execute(
  summary="Create Amazon Ads Sponsored Products campaign 'SP Auto' in profile 3456789012, $30/day, paused.",
  action="amazon ads create sp campaign",
  args=["--profile-id=3456789012", "--name=SP Auto", "--budget=30"],
)
```

## Mandatory Architecture & Match-Type Rules

1. **Zero Hard-Coded Identifiers or Secrets**: Query live `profile id`, `portfolio id`, `campaign id`, and `ad group id` values before acting; always use placeholders like `<AMAZON_ADS_PROFILE_ID>` in plans and docs.
2. **Sponsored Products Negative Keyword Constraint (CRITICAL)**: Amazon Sponsored Products supports **ONLY `NEGATIVE_EXACT` and `NEGATIVE_PHRASE`**. Never submit `NEGATIVE_BROAD` or bare `BROAD`/`EXACT`/`PHRASE` on SP negative endpoints (`422` validation failure).
3. **A10 Quality & 4-Way Campaign Isolation**:
   - Amazon Ad Rank weights `Bid × Listing Relevance × Historical Unit Session Conversion Rate & Buy Box Win %`. Confirm advertised ASINs are in stock and winning the Buy Box before scaling bids.
   - **Never** mix brand defense, generic category terms, competitor brand terms, and competitor ASIN PAT targets in one campaign. Isolate into four distinct structures:
     1. `SP_Brand_Defense` (own brand terms & defensive ASINs)
     2. `SP_Generic_Category` (non-brand category keywords + `NEGATIVE_EXACT` own-brand exclusions)
     3. `SP_Competitor_Conquest_[Brand]` (single-competitor brand keywords + `NEGATIVE_EXACT` own-brand exclusions)
     4. `SP_Competitor_ASIN_[Category]` (competitor PAT `asinSameAs` targets)
4. **Paused-First & Approval Gate**: Always create new campaigns with `--state PAUSED` (note Amazon daily budgets can pace up to +10% above cap) and obtain explicit human confirmation before enabling spend, raising budgets, or archiving (`ARCHIVED` is irreversible on Amazon Ads).

## Sequenced Workflow (Build, Negatives & Reporting)

### Step 1: Discover Marketplace Profile & Existing Structure
```text
run ppc script amazon ads list profiles
```
**Checkpoint**: Confirm the exact marketplace `countryCode` (e.g., `US` vs `CA` under `NA`), `profileId`, and seller vs vendor account type (3P Sellers require `--sku` alongside `--asin` on product ads), then list existing portfolios and campaigns so you do not create duplicates.

### Step 2: Create Paused Campaign & Capture `campaignId`
```json
{
  "script name": "amazon ads create sp campaign",
  "platform": "AMAZON",
  "args": [
    "--name", "SP_Brand_Defense_Exact",
    "--targeting", "MANUAL",
    "--budget", "50.00",
    "--start-date", "20260201",
    "--state", "PAUSED"
  ]
}
```
**Checkpoint**: Verify the JSON response returns a valid `<AMAZON_ADS_CAMPAIGN_ID>` and `state: "PAUSED"` before creating child entities. (For SB/SD builds, see `amazon ads create sb campaign` and `amazon ads create sd campaign` in references/scripts-catalog.md.)

### Step 3: Create Ad Group & Product Ad
```text
run ppc script amazon ads create sp ad group \
--campaign-id <AMAZON_ADS_CAMPAIGN_ID> \
--name "Exact - Core Brand" \
--default-bid 1.50
run ppc script amazon ads create sp product ad \
--ad-group-id <AMAZON_ADS_AD_GROUP_ID> \
--asin <AMAZON_ADS_ASIN> \
--state ENABLED
```

### Step 4: Attach Positive Targets & Negative Guards
```text
run ppc script amazon ads add sp keywords \
--ad-group-id <AMAZON_ADS_AD_GROUP_ID> \
--keyword "brand product" \
--match-type EXACT \
--bid 2.25
run ppc script amazon ads add sp negative keywords \
--campaign-id <AMAZON_ADS_CAMPAIGN_ID> \
--keywords '[{"keyword": "free", "matchType": "NEGATIVE_EXACT"}, {"keyword": "used parts", "matchType": "NEGATIVE_PHRASE"}]'
```
**Checkpoint**: Confirm zero target-creation errors (`SUCCESS` per item index) and read back campaign structure (`amazon ads get campaign structure`) to verify the campaign, child ad group, product ad, and keyword/negative states before requesting user sign-off (note: the `draft`/`ask` approval layer forces `--state PAUSED` on newly created ad groups and product ads). No cataloged `run ppc script` command exists for Sponsored Products ad-group or product-ad state updates; after explicit user approval:
1. Enable the paused ad group and product ad via verified Amazon Ads SP v3 REST `PUT` calls (`--fail-with-body`, regional endpoint for `EU`/`FE`), attaching `|| exit 1` to every (curl) assignment and `jq -e` assertion so any HTTP or per-item error halts immediately before the next mutation runs:
   - **Standalone CLI / PPC Backend mode**: Read `AMAZON_ADS_ACCESS_TOKEN`, `AMAZON_ADS_CLIENT_ID`, and `AMAZON_ADS_PROFILE_ID` from the verified workspace connection / Doppler environment (`: "${AMAZON_ADS_ACCESS_TOKEN:?}" "${AMAZON_ADS_CLIENT_ID:?}" "${AMAZON_ADS_PROFILE_ID:?}"`).
   - **Synter Web Agent mode**: `run ppc script` does not cover Sponsored Products child ad-group or product-ad activation `PUT`s, and the generic OAuth HTTP tool injects `Authorization` only (**not** `Amazon-Advertising-API-ClientId` or `Amazon-Advertising-API-Scope`). Issue the `PUT` calls via the HTTP tool only when you pass explicit `Amazon-Advertising-API-ClientId` (from verified workspace connection metadata) and `Amazon-Advertising-API-Scope` (`profileId` from `amazon ads list profiles`) headers; if `AMAZON_ADS_CLIENT_ID` is unavailable in Web Agent context, **stop and hand off the paused draft IDs (`campaignId`, `adGroupId`, `adId`) for operator activation** rather than sending incomplete headers or enabling a campaign with paused children.
```text
: "${AMAZON_ADS_ACCESS_TOKEN:?}" "${AMAZON_ADS_CLIENT_ID:?}" "${AMAZON_ADS_PROFILE_ID:?}"
SP_AUTH_HEADERS=(
-H "Authorization: Bearer ${AMAZON_ADS_ACCESS_TOKEN}"
-H "Amazon-Advertising-API-ClientId: ${AMAZON_ADS_CLIENT_ID}"
-H "Amazon-Advertising-API-Scope: ${AMAZON_ADS_PROFILE_ID}"
)
AD_GROUP_RES="$(curl -sS --fail-with-body -X PUT "https://advertising-api.amazon.com/sp/adGroups" \
"${SP_AUTH_HEADERS[@]}" \
-H "Content-Type: application/vnd.spAdGroup.v3+json" \
-H "Accept: application/vnd.spAdGroup.v3+json" \
-d '{"adGroups":[{"adGroupId":"<AMAZON_ADS_AD_GROUP_ID>","state":"ENABLED"}]}')" || exit 1
echo "$AD_GROUP_RES" | jq -e '(.adGroups.success | length == 1) and ((.adGroups.error // []) | length == 0)' || exit 1
PRODUCT_AD_RES="$(curl -sS --fail-with-body -X PUT "https://advertising-api.amazon.com/sp/productAds" \
"${SP_AUTH_HEADERS[@]}" \
-H "Content-Type: application/vnd.spProductAd.v3+json" \
-H "Accept: application/vnd.spProductAd.v3+json" \
-d '{"productAds":[{"adId":"<AMAZON_ADS_AD_ID>","state":"ENABLED"}]}')" || exit 1
echo "$PRODUCT_AD_RES" | jq -e '(.productAds.success | length == 1) and ((.productAds.error // []) | length == 0)' || exit 1
```
2. **Only after both child updates have succeeded**, switch the parent campaign to `ENABLED` (`amazon ads update campaign --campaign-id <AMAZON_ADS_CAMPAIGN_ID> --state ENABLED`), then re-run `amazon ads get campaign structure` to verify parent and child entity states are `ENABLED`.
3. **Final Ångström Verification**: Run `angstrom_verify_output` against the final `amazon ads get campaign structure` readback JSON and report the concrete entity IDs (`campaignId`, `adGroupId`, `adId`), verified live `ENABLED` states, and Ångström verification result (if `angstrom_verify_output` is unavailable, report verification as `UNAVAILABLE` rather than passed).

### Step 5: Pull Reporting v3 Metrics & Sync
```json
{
  "script name": "pull amazon ads",
  "platform": "AMAZON",
  "args": ["--days", "30"]
}
```
For granular search-term harvesting, portfolios, or SB/SD builds, inspect callable scripts before executing:
```text
inspect script: amazon ads create portfolio, amazon ads create sb campaign, amazon ads create sb ad group, amazon ads create sb ad, amazon ads add sb keywords, amazon ads create sd campaign, amazon ads create sd ad group, amazon ads add sd targets, amazon ads add sp product targets, amazon ads get campaign structure, amazon ads get reports
```

## Error Recovery

| HTTP / Error Signal | Root Cause | Required Recovery |
|---|---|---|
| `401` / `403` | Wrong `Amazon-Advertising-API-Scope` profile ID or missing LWA scope | Verify selected `profile id` matches the marketplace via `amazon ads list profiles`; run `ad-connection-triage` before asking to reconnect. |
| `422` Unprocessable | Invalid SP negative match type, missing Seller `sku`, or invalid `YYYYMMDD` date | Fix matchType to `NEGATIVE_EXACT`/`NEGATIVE_PHRASE`, supply `sku` for 3P Seller ASINs, and validate payload. |
| `429` Rate Limited | Endpoint or async report queue throttling | Honor `Retry-After` with exponential backoff + jitter; never poll reports in a tight loop. |
| Timeout on Create | Unknown upstream state | List campaigns filtered by `name` before retrying so duplicate campaigns are never created. |
---

> **Read-only plugin scope:** This listing runs read-only reporting and audit tools over Synter's `/mcp/directory` endpoint. Any recommended campaign, budget, creative, or audience changes are advisory only and must be reviewed and applied inside the ad platform UI or Synter (`https://synterai.com`).
