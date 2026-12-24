---
name: organic-publishing-mcp
description: "Drafts, validates, approves, schedules, and publishes organic social posts across LinkedIn, Facebook Pages, Reddit, and X via unified OAuth. Use when the user asks to draft an organic social post, check publishing readiness, schedule LinkedIn or X posts, or cancel scheduled publications; do not use for paid ad campaign creation or cold outbound email sequences."
---

# Organic Publishing & Social Scheduling Protocol

Inspect organic publishing readiness, create tenant-bound drafts, run provider capability preflights, record operator approvals, and schedule or publish organic social posts across LinkedIn, Meta (Facebook Pages), Reddit, and X.

## Inputs & Prerequisites

1. **Target Platform & Destination Identity** - `platform`, `account kind`, `account ref`, `platform connection id`, and `provider config key`.
2. **Post Body & Idempotency Key** - final copy within platform character limits plus a unique `idempotency key` (`1-255` chars).
3. **Unified OAuth Scopes** - connections must hold organic scopes alongside paid scopes. Always run `get organic publishing readiness` before drafting; if `ready: false`, surface `operator action` and direct the user to `/settings/credentials`.

## Supported Platform Matrix

| Platform Token | Account Kind | Account Ref Format | Character Limit | Required Scopes |
| :--- | :--- | :--- | :--- | :--- |
| `linkedin member` | `member` | `urn:li:person:<id>` | 3,000 chars | `openid`, `profile`, `w member social` |
| `linkedin company` | `company` | `urn:li:organization:<id>` | 3,000 chars | `r organization social`, `w organization social` |
| `facebook page` | `page` | `<page id>` | 63,206 chars | `pages manage posts`, `pages read engagement`, `pages show list` |
| `reddit` | `subreddit` | `r/<subreddit name>` | 40,000 chars | `identity`, `submit`, `mysubreddits` |
| `x` | `profile` | `<handle>` | 280 chars / tweet | `tweet.read`, `tweet.write`, `users.read`, `offline.access` |

## Step-by-Step Execution Lifecycle (Strict 4-Gate State Machine)

Never skip steps: `draft organic post` → `validate organic post` → `approve organic post` → `schedule organic post` (or `publish organic post`). Any edit to body or destination computes a new cryptographic `revision hash` requiring fresh validation and approval.

### Step 1: Preflight Readiness Check (`get organic publishing readiness`)
```json
{
  "platform": "linkedin member",
  "account kind": "member",
  "account ref": "urn:li:person:ZgWrR0EvWT",
  "platform connection id": 2166,
  "provider config key": "linkedin-ads"
}
```
- **Checkpoint:** Require `ready: true`, `destination identity verified: true`, and `missing scopes: []` before proceeding.

### Step 2: Create Immutable Draft (`draft organic post`)
```json
{
  "platform": "linkedin member",
  "account kind": "member",
  "account ref": "urn:li:person:ZgWrR0EvWT",
  "platform connection id": 2166,
  "provider config key": "linkedin-ads",
  "body": "Empirical analysis of $502M in viewable ad spend...",
  "idempotency key": "daily-teardown-day-02-2026-10-01"
}
```
Returns `{ "id": <post id>, "status": "draft", "revision hash": "<hash>" }`.

### Step 3: Capability Preflight (`validate organic post`)
Simulates the exact provider payload (character limits, URN/subreddit format, parameter bindings) without publishing:
```json
{
  "post id": 33,
  "revision hash": "b4e7559dfc93635b2dd8b55cead31931fc249c428564dc27efda0006fc814f2b"
}
```

### Step 4: Operator Approval (`approve organic post`)
Present the validated preview and exact destination to the user. After confirmation, transition to approved status:
```json
{
  "post id": 33,
  "revision hash": "b4e7559dfc93635b2dd8b55cead31931fc249c428564dc27efda0006fc814f2b"
}
```

### Step 5: Schedule or Publish Live
- **Schedule (`schedule organic post`):** Enqueue at an exact ISO-8601 UTC timestamp:
  ```json
  {
    "post id": 33,
    "revision hash": "b4e7559dfc93635b2dd8b55cead31931fc249c428564dc27efda0006fc814f2b",
    "scheduled for": "2026-10-01T12:30:00Z"
  }
  ```
- **Immediate Publish (`publish organic post`):** Fires immediately to the provider API; requires explicit human confirmation in `ask` / `draft` mode.

### Step 6: Queue Inspection & Cancellation
- Inspect upcoming jobs and receipts with `list scheduled posts`.
- Cancel a pending job via `cancel scheduled post` (resets status to `approved`):
  ```json
  {
    "post id": 33,
    "revision hash": "b4e7559dfc93635b2dd8b55cead31931fc249c428564dc27efda0006fc814f2b"
  }
  ```

## Safety Gates & Error Recovery

- **Revision Hash Integrity:** Never pass a stale `revision hash` after editing copy; create a new draft revision and re-run `validate organic post`.
- **Idempotency Conflict:** Reusing an `idempotency key` with identical content safely returns the existing draft; reusing it with modified text fails closed - mint a new revision suffix (e.g. `-v2`).
- **Autonomous Cron Safeguards:** On scheduled runs, check the receipts ledger (`<repo-root>/scripts/data/daily-teardowns-ledger.json`) first to skip already-published days (`--auto-today`), persist live post IDs/URLs/timestamps after publish, and post the receipt link to `#growth`.

## Output Format

Return a **Publishing Receipt** with `post id`, `platform`, `account ref`, `revision hash`, `status` (`draft` | `validated` | `approved` | `scheduled` | `published`), scheduled/published UTC timestamp, and live post URL when published.
---

> **Read-only plugin scope:** This listing runs read-only reporting and audit tools over Synter's `/mcp/directory` endpoint. Any recommended campaign, budget, creative, or audience changes are advisory only and must be reviewed and applied inside the ad platform UI or Synter (`https://synterai.com`).
