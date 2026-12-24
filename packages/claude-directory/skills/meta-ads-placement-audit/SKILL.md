---
name: meta-ads-placement-audit
description: "Audit Meta Ads delivery across publisher platforms and positions to detect CPM spikes, Audience Network waste, and 9:16 aspect-ratio mismatches. Use when the user asks to break down Meta spend by placement, exclude Audience Network, split Feed vs Stories/Reels ad sets, or fix pillarboxing on Reels; do not use for full campaign creation from scratch or copy A/B testing."
---

# Meta Ads Placement & Aspect-Ratio Audit

Audit Meta (`META`) delivery across `publisher platform` and `platform position` to uncover Audience Network click waste, Reels/Stories CPM penalties, and `1:1` / `16:9` aspect-ratio pillarboxing inside `9:16` vertical placements.

## Inputs & Prerequisites

1. **Target `object-id`:** Active Meta campaign or ad set ID (`<META_CAMPAIGN_OR_ADSET_ID>`) discovered from the workspace's connected `META` account.
2. **Lowercase abbreviated `--date-preset`:** Must be one of `today`, `yesterday`, `last 3d`, `last 7d`, `last 14d`, `last 28d`, `last 30d`, `last 90d`, `this month`, `last month`, `this quarter`, `last quarter`, `this year`, `last year`, `maximum` (`LAST_30_DAYS` fails argparse).

## Execution Workflow

### Step 1 - Pull Placement Breakdown (`meta ads get insights`)

```json
{
  "script name": "meta ads get insights",
  "platform": "META",
  "args": [
    "--object-id", "<META_CAMPAIGN_OR_ADSET_ID>",
    "--date-preset", "last 30d",
    "--breakdowns", "publisher platform,platform position"
  ]
}
```

Attribute spend strictly from each row's `breakdowns` object (e.g., `{"publisher platform": "audience network", "platform position": "an classic"}`) - never infer placement from CPM alone.

### Step 2 - Diagnose Against the Placement Check Matrix

| Placement Symptom | Root Cause | Recommended Fix |
|---|---|---|
| **Reels / Stories CPM `> 2x` Feed CPM** | `1:1` or `16:9` asset pillarboxed on `9:16` surface (cuts hook rate `30-50%`) | Generate `9:16` (`1080×1920`) vertical video (`ai-ugc-ads` / `generate video ad` / `generate ugc ad --aspect-ratio 9:16`) or static `generate image --size meta-story`, then attach via PAC |
| **Audience Network high CTR, `~0%` CVR** | Accidental mobile-app taps / low-intent display | Exclude `audience network` on the ad set (do **not** pause the whole campaign) |
| **Feed CPA `< Target`, Stories CPA `> 3x Target`** | Message lacks `0-3s` vertical Story hook | Split positions (`--facebook-positions feed --instagram-positions stream` vs. `story,reels`) - `--publisher-platforms` alone cannot split Feed from Stories/Reels |

### Step 3 - Preview & Apply Targeted Placement Edits (Approval-Gated)

1. **Preview with `--dry-run` first**, present the placement waste table to the user, and wait for confirmation before mutating live ad sets.
2. **Exclude a wasteful platform safely (`--exclude-publisher-platforms`):**
   ```json
   {
     "script name": "meta ads update adset",
     "platform": "META",
     "args": ["--adset-id", "<META_ADSET_ID>", "--exclude-publisher-platforms", "audience network", "--dry-run"]
   }
   ```
   `--exclude-publisher-platforms` reads the ad set's current placement list, removes only named platforms (without widening Facebook-only ad sets), and strips orphaned `audience network positions` automatically. Use `--publisher-platforms` only when setting the full list explicitly.
3. **Split Feed vs. Stories/Reels:** Pass `--facebook-positions feed --instagram-positions stream` (Feed) or `--facebook-positions story,reels --instagram-positions story,reels` (vertical).

## Safety Gates & Error Recovery

- **NEVER pass `--replace-targeting` for placement edits:** `--replace-targeting` wipes every unsent targeting key and reverts placements to Advantage+ (turning Audience Network **back ON**).
- **Exclude placement rather than pausing mixed campaigns:** Preserve profitable Feed/Reels inventory; pause the whole campaign only when every placement misses ICP.
- **Argparse error on date preset:** Immediately replace uppercase `LAST_30_DAYS` with lowercase `last 30d` in the same turn.

## Output Deliverable

Return a placement breakdown table (`Publisher Platform | Position | Spend | CPM | CTR | Conversions | CPA | Action`) plus `--dry-run` payload diff awaiting user approval.
---

> **Read-only plugin scope:** This listing runs read-only reporting and audit tools over Synter's `/mcp/directory` endpoint. Any recommended campaign, budget, creative, or audience changes are advisory only and must be reviewed and applied inside the ad platform UI or Synter (`https://synterai.com`).
