---
name: campaign-structure-auditor
description: "Audit a Google Ads account's structure: ad group focus, keyword duplication, match-type distribution, cross-campaign conflicts, and naming consistency. Use when a user wants an account audit, asks why an account is hard to manage, or suspects duplicate keywords or messy structure."
---

# Campaign Structure Auditor

> **No sign-in needed to start.** If Synter tools are not connected, follow the **try** skill: analyze the user's pasted export or the labeled sample account. Account checks and tool calls below apply once Synter is connected.

Good structure is why an account is cheap to run and easy to read. This audit finds the structural drag before it costs money. Reads only; fixes are separate, approved changes.

Confirm the account with `list_connected_accounts`, inspect structure with `audit_account_structure`, and use `pull_google_ads_performance` to prioritize findings by spend. Request a platform export for any keyword, negative, or match-type details not returned.

## What to audit

- **Ad group focus:** each ad group should own a tight theme so its RSAs stay relevant. Sprawling ad groups with unrelated keywords drag Quality Score and CTR.
- **Keyword duplication:** the same keyword in multiple ad groups or campaigns makes them bid against each other and inflate CPC. Flag duplicates and where they overlap.
- **Match-type distribution:** a healthy mix with control. Broad-heavy accounts without strong negatives leak spend (see **negative-keywords**); all-exact accounts miss reachable demand.
- **Cross-campaign conflict:** two campaigns competing for the same query. Resolve with campaign-level negatives so each owns its intent.
- **Negatives coverage:** shared and campaign-level lists in place, or new match surface is unguarded.
- **Naming consistency:** a readable, consistent naming grammar. Inconsistent names make the account unmanageable and break UTM reconciliation (see **utm-builder**).

## Report

Rank findings by cost and effort: what wastes the most spend, what is the quickest structural fix. For each, name the specific campaigns or ad groups and the concrete change. Then hand the fixes to the account owner and re-audit after they are applied.

## Rules

- Point to real campaigns, ad groups, and keywords with the IDs the tools return; never generalize without evidence.
- Weight findings by spend impact, not tidiness for its own sake.
- Structural fixes are changes for the account owner, applied one at a time and re-checked.
