---
name: unified-conversion-sync
description: "Map, hash, deduplicate, and upload server-side and offline conversion events across Google, Meta, X, Reddit, and TikTok conversion APIs. Use when the user asks to send server-to-server conversions, bulk-import CRM closed-won deals, configure cross-platform event mappings, or check offline sync health; do not use for client-side browser pixel installation (use conversion-tracking)."
---

> **Script names below are illustrative.** Resolve the real name and its
> exact arguments with `list available scripts` and `inspect script` before
> calling - several examples in this file name scripts that are not in the
> public catalog.

# Unified Conversion Sync

Synchronize server-side (CAPI/S2S) and offline CRM conversion events across Google Ads, Meta, X, Reddit, and TikTok with SHA-256 PII hashing and `event_id` deduplication.

## Prerequisites & Inputs

1. **Tool Resolution**: Run `list available scripts` and `inspect script` first to confirm the certified conversion upload script and flags in the active workspace.
2. **Connected Destinations**: Verify active OAuth / CAPI credentials and destination conversion actions or pixel IDs for each target platform (`google`, `meta`, `x`, `reddit`, `tiktok`).
3. **Required Event Fields**:
   - `event name` (mapped internal event such as `purchase`, `lead`, `signup`)
   - `event_id` (deterministic unique ID, e.g., CRM deal ID or order ID, for deduplication)
   - `timestamp` (ISO 8601 UTC, within platform lookback windows - max 90 days for Google `gclid`)
   - At least one match key: click ID (`gclid`, `fbclid`, `twclid`, `rdt_cid`, `ttclid`) and/or consent-cleared PII (`email`, E.164 `phone`).

## Supported Platforms & Registered `run ppc script` Coverage

Use **only** registered `run ppc script` scripts (verified via `list available scripts` / `inspect script`). If a target platform or mode (test vs live) has no registered `run ppc script` equivalent, **stop `run ppc script` syncing for that platform** and route continuous server-to-server forwarding through `pixel-destinations` instead - never invoke unregistered scripts.

| Platform | Server-Side API | Registered `run ppc script` Equivalent | Supported `run ppc script` Modes |
|----------|-----------------|----------------------------------------|----------------------------------|
| Google Ads | Offline Conversion Import API | `google ads upload offline conversions`, `google ads create conversion`, `google ads list conversions`, `google ads get conversion tracking` | **Dry-run / Validate** (`--dry-run`, `--validate-only`) + **Live CSV/CRM Import** (`--csv-file`, `--csv-url`, `--csv-data`) |
| Reddit | Conversions API v3 | `reddit ads create conversion`, `reddit ads create test event` | **Test** (`--test-mode` / `--test-id` or `reddit ads create test event`) + **Live Single Event** (`reddit ads create conversion`) |
| Meta | Conversions API (CAPI) | `meta ads create test event`, `meta ads update conversion event` | **Test Only** (`--test-event-code` always set on `meta ads create test event`). *No registered live S2S/CSV upload script - stop `run ppc script` live sync and use `pixel-destinations`.* |
| TikTok | Events API | `tiktok ads create test event` | **Test Verification Only** (`--test-event-code`). *No registered live CRM batch backfill script - stop `run ppc script` live sync and use `pixel-destinations`.* |
| X | Conversion API (S2S) | `x ads create conversion`, `x ads manage web tag` *(tag/action config only)* | **None for event upload** - *stop `run ppc script` event sync for X and route `twclid` Measurement API delivery via `pixel-destinations`.* |

## Execution Workflow

### Step 1: Resolve Registered Actions & Cross-Platform Mapping

Inspect destination actions and build the event mapping against the canonical schema in `references/platform-mappings-and-csv.md` (creating missing conversion actions where supported):

```text
run ppc script google ads list conversions
run ppc script x ads manage web tag --action list
```

### Step 2: Validate Delivery in Registered Test / Dry-Run Mode

Before sending any live conversion data, validate payloads using each platform's registered test or dry-run script (and **stop** `run ppc script` dispatch for platforms like X that have no registered event-upload script):

```text
Google Ads: dry-run / validate-only check on an offline CRM CSV batch
run ppc script google ads upload offline conversions \
--csv-file conversions.csv \
--conversion-action-name "CRM Purchase" \
--validate-only \
--dry-run
Reddit Ads: single-event schema & hashing check in test mode
run ppc script reddit ads create conversion \
--pixel-id "pixel 123" \
--event-type "Lead" \
--external-id "lead 12345" \
--email "prospect@company.com" \
--test-mode \
--test-id "TEST_SYNTER"
Meta & TikTok: safe Events Manager test-tab verification only
run ppc script meta ads create test event \
--pixel-id "1234567890" \
--event-name "Lead" \
--email "prospect@company.com" \
--test-event-code "TEST_SYNTER"
run ppc script tiktok ads create test event \
--pixel-code "PIXEL_123" \
--event "SubmitForm" \
--test-event-code "TEST_SYNTER"
```

### Step 3: Dispatch Live Events Only on Platforms with Registered Upload Scripts

After dry-run/test validation passes and user approval is confirmed for bulk backfills, execute live uploads **only** on platforms with a registered live upload script (`Google Ads` CSV import and `Reddit` CAPI). For `Meta`, `TikTok`, and `X`, stop `run ppc script` live dispatch and report that continuous live S2S forwarding runs through `pixel-destinations`:

```text
Live Google Ads CRM closed-won CSV upload (after --dry-run + user approval)
run ppc script google ads upload offline conversions \
--csv-file salesforce closed won.csv \
--conversion-action-name "CRM Purchase" \
--default-currency "USD"
Live single conversion to Reddit CAPI v3 (omit --test-mode)
run ppc script reddit ads create conversion \
--pixel-id "pixel 123" \
--event-type "Purchase" \
--external-id "order 12345" \
--email "user@example.com" \
--click-id "rdt abc123" \
--value 99.99 \
--currency "USD"
```

### Step 4: Audit Post-Upload Conversion Health

Verify conversion action status and destination health using registered diagnostic scripts and `verify pixel destinations` (when `pixel-destinations` is active):

```text
run ppc script google ads get conversion tracking
run ppc script google ads list conversions
```

## Safety & Approval Gates

- **Consent & Privacy Gate**: Only transmit PII for users with valid tracking/marketing consent. Normalize (trim, lowercase) and SHA-256 hash all PII before upload; never log raw emails or phone numbers in reports.
- **Deduplication Gate**: Never generate random UUIDs on retry. Preserve the original `event_id` on platforms and pipelines that transmit a stable per-conversion deduplication key (such as Google Ads order/click-timestamp imports and `pixel-destinations` CAPI forwarding). Note: `reddit ads create conversion` maps `--external-id` to `user.external id` (user match key) and does **not** currently emit a stable `metadata.conversion_id`, so retries of `reddit ads create conversion` and browser Reddit Pixel events are **not** deduplicated - do not claim Reddit event deduplication on `run ppc script` calls or re-send live Reddit events blindly.
- **Bulk Backfill & Unsupported-Platform Gate**: Require explicit user confirmation of row count, total conversion value, date range, and target platforms after `--dry-run` before running a live `google ads upload offline conversions` import, and stop `run ppc script` syncing for any platform lacking a registered live upload script.

## Error Recovery & Fallbacks

| Error Code | Root Cause | Recovery Action |
|------------|------------|-----------------|
| `MISSING_CLICK_ID` | Click ID absent on CRM record | Fall back to enhanced matching (`--email` and E.164 `--phone`) where supported |
| `INVALID_TIMESTAMP` | Event older than lookback window (>90d) | Filter expired rows out of CSV backfill and report excluded count |
| `DUPLICATE_EVENT` | `event_id` already accepted by platform | Treat as idempotent success; do not re-emit with a mutated ID |
| `RATE_LIMITED` | Provider API quota burst | Retry failed platform targets with exponential backoff using the same `event_id` |
| `INVALID_HASH` | Malformed PII digest | Trim whitespace, lowercase, ensure E.164 `+` prefix on phone, re-hash with SHA-256 |
| `TOKEN_EXPIRED` | OAuth grant stale or missing scope | Refresh the connection in Synter or run `ad-connection-triage` before retrying |

## Output Contract & Concrete Example

Return a structured sync receipt containing:
- **Mapping & Scope**: Internal event name, mapped platform actions, date range, registered script used (or explicit stop/handoff notice where no registered `run ppc script` upload exists), and mode (`test-mode`, `dry-run`, or `live`).
- **Delivery Totals**: Events attempted, accepted, deduplicated, skipped (expired/unmatched/unsupported via `run ppc script`), and verified via post-upload readback (`angstrom_verify_output`).

**Example - Qualified Lead Sync Request Across Google, Reddit, and Meta:**
1. Run `google ads upload offline conversions --csv-file leads.csv --conversion-action-name "Qualified Lead" --validate-only --dry-run`, `reddit ads create conversion --pixel-id "pixel 123" --event-type "Lead" --external-id "lead 12345" --email "prospect@company.com" --test-mode`, and `meta ads create test event --pixel-id "1234567890" --event-name "Lead" --email "prospect@company.com" --test-event-code "TEST_SYNTER"` to verify schema and hashing.
2. After user approval, execute live `google ads upload offline conversions` (without `--dry-run` / `--validate-only`) and live `reddit ads create conversion` (without `--test-mode`), stop `run ppc script` live dispatch for Meta (routing live Meta CAPI forwarding to `pixel-destinations`), and confirm Google tracking status via `google ads get conversion tracking`.

## Reference Files

- references/platform-mappings-and-csv.md - Bulk CSV schema, enhanced matching matrix, default event mapping JSON, per-platform credentials, and deduplication receipt format.
- Bundled standalone CLI modules (`scripts/` folder, offline reference only - do not pass to `run ppc script`): `bulk import.py`, `check sync status.py`, `configure mapping.py`, `generate sync report.py`, `platform conversion adapters.py`, `send conversion.py`.
---

> **Read-only plugin scope:** This listing runs read-only reporting and audit tools over Synter's `/mcp/directory` endpoint. Any recommended campaign, budget, creative, or audience changes are advisory only and must be reviewed and applied by the account owner inside the ad platform UI.
