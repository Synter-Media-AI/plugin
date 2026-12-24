---
name: stackadapt-ads-mcp
description: "Manage StackAdapt programmatic campaigns, pixels, ABM audiences, and reports."
---

# StackAdapt Ads MCP

> **Custom Tier Access & Gating:** StackAdapt is a Custom-gated platform requiring manual provisioning. When a workspace lacks an active StackAdapt connection, never emit raw API/auth errors; state clearly that accessing **StackAdapt** requires upgrading to the **Custom plan** and booking a meeting with the Synter team to complete account provisioning.

Operate StackAdapt programmatic campaigns (`display`, `native`, `video`, `CTV`, `audio`, `DOOH`, `rich media`) over `https://api.stackadapt.com/graphql`. Synter injects `STACKADAPT_API_KEY` and `STACKADAPT_ADVERTISER_ID` automatically for `platform: "STACKADAPT"`.

```mermaid
flowchart LR
    A["Advertiser"] --> CG["Campaign Group<br/>(budget container)"]
    CG --> C["Campaign<br/>(channel line item)"]
    C --> AD["Ad<br/>(creative / banner)"]
```

## Prerequisites & Two Critical Namespace Rules

### 1. Two ID Namespaces - Never Cross Them
| ID Type | Shape | Source | Used By |
|---|---|---|---|
| **Synter connection ID** | `stackadapt-<userId>` | `list connections` / IDE picker | `switch account` |
| **StackAdapt advertiser ID** | Numeric (e.g. `136781`) | `get stackadapt advertisers` | `--advertiser-id`, `switch stackadapt advertiser` |

Omit `--advertiser-id` on scripts when using the connection's mapped advertiser; never pass `stackadapt-...` as `--advertiser-id` or a numeric advertiser ID to `switch account`.

### 2. Two Audience Namespaces - Always Read Both
Reading only `get stackadapt profile lists` misses first-party and partner segments (e.g., advertiser `137202` has 0 profile lists and 13 active `Anteriad_*` custom segments). Always run `stackadapt list audiences`:
- `--kind all` (default) reads **Profile lists** (Data Hub email/CRM, advertiser-scoped) + **Custom segments** (top-level `customSegments` - B2B, domain ABM, Lotame/3P, rule-built; used by `build stackadapt campaign.audience.custom segment ids`).
- Supports `--kind custom segments`, `--search <substr>`, `--audience-id <id>`, `--types B2B` (or `USER_UPLOADED`, `THIRD_PARTY`, etc.), `--include-public`, and pagination (`--first` × `--max-pages`, reporting bounded gaps in `counts`/`warnings`).

## Supported Scripts & Native Tools

| Workflow | Registered Backend Scripts | Native Campaign IDE Tools |
|---|---|---|
| **Discovery (read)** | `stackadapt list advertisers`, `stackadapt list campaigns`, `stackadapt list ads`, `stackadapt list audiences`, `stackadapt list inventory` | `get stackadapt advertisers`, `get stackadapt campaigns`, `get stackadapt profile lists`, `search stackadapt audiences`, `search stackadapt campaigns by account` |
| **Reporting (read)** | `stackadapt pull metrics` (`--days` or `--from`/`--to`, `--granularity`), `stackadapt pull abm report` (`B2B_DOMAIN` delivery) | `pull stackadapt ads performance`, `pull stackadapt abm report` |
| **Campaign & Ad (write)** | `stackadapt pause campaign`, `stackadapt update campaign budget`, `stackadapt update campaign group`, `stackadapt rename campaign`, `stackadapt update ad` | `create stackadapt campaign group`, `update stackadapt campaign group`, `rename stackadapt campaign group`, `build stackadapt campaign` (preferred over legacy `create stackadapt campaign`), `rename stackadapt campaign`, `create stackadapt creative`, `create stackadapt ads`, `create stackadapt ad`, `rename stackadapt ad`, `update stackadapt ad click url`, `set stackadapt campaign state`, `enable campaign` |
| **Pixels & Audiences (write)** | `stackadapt create pixel`, `stackadapt update pixel`, `stackadapt create audience` (`--emails` or `--company-domains`), `stackadapt upload audience` | `create stackadapt pixel`, `attach stackadapt campaign pixel`, `remove stackadapt campaign pixel`, `create stackadapt abm audience` |

*(There is no `stackadapt create campaign` backend script - use `build stackadapt campaign`.)*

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
  summary="Create StackAdapt display campaign 'Q1 Retargeting Display' for advertiser 152350, $15/day, $5 CPM, Dec 4 to Dec 31, geo 2840 and 3001, audience 2800350, draft.",
  action="build stackadapt campaign",
  args=["--name=Q1 Retargeting Display", "--channel-type=display", "--advertiser-id=152350", "--daily-budget=15", "--bid-amount=5", "--bid-type=CPM", "--start-time=2026-12-04T09:00:00-05:00", "--end-time=2026-12-31T23:59:00-05:00", "--geo-id=2840", "--geo-id=3001", "--audience-id=2800350", "--is-draft=true"],
)
```

## Mandatory Launch SOP: Structure BEFORE Creative

Never generate images or videos before campaign write access and structure are verified (`generate ad images` with `platform: "STACKADAPT"` is runtime-blocked with `STRUCTURE_BEFORE_CREATIVE_REQUIRED` until `build stackadapt campaign` succeeds, unless `creative only: true` is explicitly requested for mockups with no launch).

1. **Phase 0 - Access Preflight (Free):**
   - Run `switch account` if `ACCOUNT_SELECTION_REQUIRED`, then confirm mapped advertiser via `get stackadapt advertisers`. (Read success does NOT prove write permission.)
2. **Phase 1 - Targeting Discovery & Campaign Structure (Write Test):**
   - Discover supply with `stackadapt list inventory` (`inventory package ids`, `supply source ids`) and existing segments via `stackadapt list audiences --kind custom segments`. For domain ABM, mint the segment first via `stackadapt create audience --company-domains` or `create stackadapt abm audience`.
   - Run `angstrom build review` to verify mandatory B2B seniority locks, `negative domains`, and regional `negative location ids` (see references/api-quirks-and-icp-hygiene.md).
   - For multi-campaign launches, call `create stackadapt campaign group` once and pass `campaign group id` to children; for single-campaign launches, omit `campaign group id` (auto-created).
   - After user plan approval, call `build stackadapt campaign` once with `dry run: false` and tomorrow/future `start date` - always DRAFT. `go live: true` is rejected; activation requires explicit approval via `enable campaign`.
   - Read back via `stackadapt list campaigns` and surface `https://app.stackadapt.com/campaigns/{id}`.
3. **Phase 1b - Track-First Conversion Preflight (Anti-Screenshot Rule):**
   - **Never ask for UI screenshots** and never claim a pixel is firing from the create response alone (StackAdapt's API has no `list pixels` read query; verify in UI Platform Settings + live `tags.srv.stackadapt.com`).
   - **Path A (Standalone / Recommended):** Call `stackadapt create pixel` (`--url-contains` for page views or `--event-key` for in-page actions, optional `--post-time`, omit `--revenue-type` unless fixed `STATIC` `--static-revenue` or `DYNAMIC` `--passback revenue VALUE`) without `--campaign-id`, deliver the snippet for staging QA, then bind via `build stackadapt campaign.audience.conversion pixel ids` or `attach stackadapt campaign pixel` (use `secondary conversion pixel ids` / `--as-secondary` for observation-only; `retargeting pixel ids` builds audiences, not conversion tracking).
   - **Path B (Integrated):** Pass `--campaign-id` during `stackadapt create pixel`. Use `stackadapt update pixel` to edit firing rules in place (cannot switch to `DYNAMIC` revenue).
4. **Phase 2 - Audience Upload:**
   - First-party email lists use `stackadapt create audience` + `stackadapt upload audience` (batched 1,000). Never substitute `build signal audience` (Meta/LinkedIn only) when the user asked for StackAdapt.
5. **Phase 3 - Creative & Ad Batch:**
   - For **StackAdapt Video, CTV, In-Stream, Out-Stream, and DOOH** creative production, load **`streaming-tv-video-ads`** first (enforces Step-0 workspace brand pull, film dramaturgy, Separate-Plate UI rules, `-24 LUFS` CTV / `-14 LUFS` Web / silent DOOH mastering via `master multi format.py`, and executable anti-slop validation via `ctv qa gate.py`).
   - Check `get platform creative specs (read-only advisory) (STACKADAPT)` and brand assets first. Pass exact `width`/`height` to `create stackadapt creative` (Display: `300×250` default, `728×90`, `160×600`, `300×600`, `970×250`, etc. - never `1200×628`; Native: `1200×627`, `600×600`, `800×600`).
   - Attach ads in one idempotent `create stackadapt ads` batch (`name`, `creative id`, `preview asset url`) or `create stackadapt ad` for a single ad. Preserve explicit ad names and destination URLs verbatim (use `rename stackadapt ad` / `update stackadapt ad click url` for in-place edits).
6. **Phase 4 - Readback & Gated Activation:**
   - Verify ads via `stackadapt list ads` (never `get all campaigns`). Starting spend requires explicit approval via `enable campaign` (note: `enable campaign` leaves a campaign in `draft` if account billing or targeting is incomplete - report exact readback status honestly).

## Safety & Approval Gates

- **Draft-First & Pending Actions:** New campaigns are always DRAFT (`go live: true` is rejected). `--state PAUSED` runs immediately, whereas `--state ACTIVE`, `enable campaign`, `set stackadapt campaign state` resume, budget edits (`stackadapt update campaign budget`, `stackadapt update campaign group`), renames, and pixel attach/remove persist a `pending review` Pending Action. Never re-issue a `pending review` call to bypass approval.
- **Multi-Flight Safety:** Multi-flight Campaign Group or Campaign budget/date updates require explicit `flight id` / `--flight-id`.
- **Mandatory B2B ICP Guardrails:** Block `.gov`/`.edu`/healthcare/freemail domains, require decision-maker seniorities (`Director`+), keep `expandable: false`, attach `negative domains` + regional `negative location ids`, and never set a non-DOOH campaign live without ≥1 verified B2B `custom segment id`.

## Error Recovery & Fallbacks

- **`auth.resource.denied` ("You don't have access to this resource"):** API key belongs to a Read-only/Reporting role or write-restricted seat. **STOP after ONE failure** (do not retry or ask to reconnect the same key). Instruct the user to generate an Admin/Advertiser API key under **StackAdapt → Platform Settings → API** (or share the GraphQL `traceId` with their StackAdapt rep) and offer the manual-UI settings table.
- **`PARTIAL` on `create stackadapt ads`:** Report exact failed items and resume without recreating already-verified ads.
- **Managed-seat empty custom segments:** Check `warnings` for withheld seat-wide (`advertiserRestricted: false`) segments; explain that reading seat-wide client segments requires a client-owned API key.

## Output Contract & Concrete Example

Return advertiser ID, Campaign Group / Campaign / Ad IDs, `https://app.stackadapt.com/campaigns/{id}` links, readback status (`draft` / `paused` / `serving`), and any `pending review` approval gate.

**Example - List campaigns and stage a Track-First event pixel:**
1. Read campaigns: `{"script name": "stackadapt list campaigns", "platform": "STACKADAPT", "args": ["--advertiser-id", "12345"]}`
2. Mint standalone pixel: `{"script name": "stackadapt create pixel", "platform": "STACKADAPT", "args": ["--name", "Demo_Submit_Pixel", "--event-key", "demo submit", "--post-time", "30", "--advertiser-restricted"]}`
3. Return `pixel id` and snippet for web staging QA before running `build stackadapt campaign`.

## Reference Files

- Read references/api-quirks-and-icp-hygiene.md for GraphQL schema quirks (`Bigint` fields, string floats, `CustomSegment` interfaces), 2026 video/audio creative specs, and the complete 4-layer Negative Domain & Geo-Fencing exclusion lists.
---

> **Read-only plugin scope:** This listing runs read-only reporting and audit tools over Synter's `/mcp/directory` endpoint. Any recommended campaign, budget, creative, or audience changes are advisory only and must be reviewed and applied inside the ad platform UI or Synter (`https://synterai.com`).
