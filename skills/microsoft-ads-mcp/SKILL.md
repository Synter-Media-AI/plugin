---
name: microsoft-ads-mcp
description: "Manage Microsoft Advertising (Bing) search and display campaigns, ad groups, customer list audiences, negative keywords, schedules, and reporting. Use when the user asks to pull Microsoft Ads performance, create or cascade-update Bing campaigns and ad groups, refresh CustomerList members, or audit Quality Index; do not use for Google Ads mutations or non-Bing search."
---

# Microsoft Ads MCP

> **Cascade enable/pause & status enum:** Setting a Microsoft Ads campaign Active serves **nothing** while child ad groups stay Paused. Pass `--status ACTIVE|PAUSED` (**not** `ENABLED`) with `--cascade` on `microsoft ads update campaign` (applied automatically by Web Agent routing), then read back child ad groups to verify delivery.

Operate Microsoft Advertising (Bing Search, Audience, Online Video / Xandr CTV) via `run ppc script` with `platform="MICROSOFT"` (OAuth credentials and selected `--account-id` auto-injected from Nango).

## Inputs & Prerequisites

1. **Selected `--account-id`:** Resolve from workspace connections and pass `--account-id <account id>` explicitly when available.
2. **Destination & Quality Index guardrails:** Paid destinations must be content landing pages carrying UTMs (never raw signup/onboarding forms). Isolate every competitor brand into its own Single-Topic Ad Group (`Search_Competitor_[BrandName]`) paired with `/vs/[competitor]` pages and service negatives (`login`, `support`, `careers`, `portal`, `app`, `status`) so Microsoft's `1-10` **Quality Index** (`Expected CTR`, `Ad Relevance`, `Landing Page Experience`) never collapses to `1-2/10` (`200-400%` CPC penalty).

## Supported Scripts

| Category | Scripts |
|---|---|
| Campaign reads & reporting | `microsoft ads list campaigns`, `pull microsoft ads`, `microsoft_ads_get_search_terms`, `microsoft_ads_get_keyword_performance`, `microsoft_ads_get_keywords` |
| Campaign create & updates | `create microsoft campaign`, `microsoft ads update campaign` (`--status PAUSED\|ACTIVE`, `--daily-budget <dollars>`, `--cascade`, `--action archive`) |
| Ad groups | `microsoft ads get ad groups`, `microsoft ads add ad group`, `microsoft ads update ad group` (`--action archive`) |
| CustomerList audiences | `microsoft ads get audiences`, `microsoft ads create audience`, `microsoft ads update audience members` |
| Conversions & test events | `microsoft ads create conversion`, `microsoft ads update conversion` (`--exclude-from-bidding`/`--include-in-bidding`, `--count-type`, `--status`, `--dry-run`), `microsoft ads create test event` |
| Negatives, schedules & QA | `microsoft ads add negative keywords` (`BROAD`/`PHRASE`/`EXACT`), `microsoft ads set ad schedule`, `microsoft ads validate campaign structure` |

## Execution Workflow

1. **Pull Performance & Structure (Read-Only):**
   - Run `pull microsoft ads` (30-day window), `microsoft ads list campaigns`, `microsoft ads get ad groups`, and `microsoft ads validate campaign structure`.
   - Audit search queries, device/geo splits, search partner share, and Quality Index (`< 5/10` requires relevance remediation before budget cuts).
2. **Tighten Negatives & Schedules Before Cutting Spend:**
   - Apply negative keywords (`microsoft ads add negative keywords`) and dayparting (`microsoft ads set ad schedule`) after user confirmation.
3. **Update Campaigns & Ad Groups In-Place (Never Recreate to Edit Budget/Status):**
   - Use `microsoft ads update campaign` and `microsoft ads update ad group` (reserve `--action archive` strictly for terminal `Deleted` cleanup after listing full contents and confirming with the user).
4. **Create or Refresh CustomerList Audiences (~1,000 Matched-User Floor):**
   - `microsoft ads create audience` uploads members **only on initial creation** (repeat calls on an existing name skip upload for idempotency).
   - Use `microsoft ads update audience members` for every subsequent refresh:
     ```json
     {"script name": "microsoft ads update audience members", "platform": "MICROSOFT", "args": ["--audience-id", "<AUDIENCE_ID>", "--emails-url", "https://.../leads.txt"]}
     ```
   - `--action`: `Add` (default), `Remove`, or **`Replace` (wipes all existing members - use only when supplying the complete replacement file)**. Pass raw `--emails*` (auto-trimmed, lowercased, SHA-256 hashed) **or** pre-normalized `--hashed-emails*` (never mix both). Microsoft requires `~1,000` matched users before serving.

## 2026 Creative Specs & Safety Gates

- **RSA copy:** Headline `30 chars`, Description `90 chars`. **Display:** `300×250`, `728×90`, `160×600`, `336×280`, `970×250`, `320×50`, `1200×628`, `1200×1200` (HTML5 `<= 150 KB`). **Video / Xandr CTV:** `16:9` only, `15s`/`30s`, `MP4` VAST `>= 720p`, `>= 2500 kbps`, `<= 1.8 GB`, sound-on. Run `synthetic-media-disclosure` on AI-generated/cloned-voice creatives.
- **Safety & error recovery:** Require explicit user approval before budget, status, archive, or `Replace` audience mutations. If `ENABLED` was passed by mistake, retry immediately with `ACTIVE`.

## Output Deliverable & Example

Perform native provider readback and run Synter Ångström output verification (`angstrom_verify_output` with same-run `tool results`) as the final step. Report verified live status (confirming parent campaign and cascaded child ad-group states), exact entity IDs (`account id`, `campaign id`, `ad group id`, `audience id`), provider readback values (daily budget, Quality Index diagnostics, audience match counts `< 1,000`, applied negatives), and explicitly distinguish verified live state from staged or unverified items.

```json
{"script name": "microsoft ads list campaigns", "platform": "MICROSOFT", "args": ["--account-id", "<account id>"]}
```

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
  summary="Create Microsoft Ads campaign 'Brand' in ad account 187654321, $20/day, paused.",
  action="microsoft ads create campaign",
  args=["--account-id=187654321", "--name=Brand", "--daily-budget=20"],
)
```

`execute` takes the script name `microsoft ads create campaign`;
`create microsoft campaign` is the Campaign IDE tool for the same create.
---

> **Read-only plugin scope:** This listing runs read-only reporting and audit tools over Synter's `/mcp/directory` endpoint. Any recommended campaign, budget, creative, or audience changes are advisory only and must be reviewed and applied inside the ad platform UI or Synter (`https://synterai.com`).
