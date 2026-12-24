# Synter Ads

Draft Google Ads, Meta, LinkedIn and TikTok campaigns from Claude and launch them in Synter after review, plus free ad reports and wasted-spend audits across 30+ ad platforms. Connect Google Ads, Meta Ads, TikTok, LinkedIn, Reddit, X, Microsoft Ads, Amazon Ads, ChatGPT/OpenAI Ads, StackAdapt, Vibe, Demandbase, Taboola, GA4, Shopify, and Search Console over browser OAuth in Claude (web, Desktop, Cowork, and Claude Code).

## Try these first prompts

1. `/synter:quickstart` to sign in over browser OAuth and verify your connected workspace and ad accounts.
2. `/synter:draft-campaign` or `/synter:launch-campaign` to draft a paused cross-channel campaign plan with ad copy, run preflight checks, and generate a Synter Campaign IDE review link.
3. `/synter:fix-wasted-spend` or `/synter:scale-winner` to audit zero-conversion bleed or validated winners and stage a paused remediation or scaling plan.
4. `/synter:approvals` to inspect held safety alerts, campaign plans, and pending actions and record explicit human approval or rejection decisions.
5. `/synter:morning-audit`, `/synter:wasted-spend`, `/synter:pacing`, `/synter:kill-or-scale`, `/synter:roas`, or `/synter:ads-drop` for instant diagnostics and cross-channel reporting.
6. No ad accounts connected yet? Paste any CSV export or ad-manager screenshot for an instant audit (`/synter:csv-screenshot-ad-audit`), or share your website URL for a public ad library, campaign opportunity, and AI visibility check.

## What this plugin can change

This Claude Directory package connects to `https://mcp.synterai.com/mcp/claude` with **120 read tools** (`tools:read`) plus **6 approval-gated write tools** (`tools:write`). Account lookups, audits, forecasts, and reports run directly. Write tools are limited to planning, draft copy, and approval recording inside Synter:

- `create_campaign_plan` (`tools:write`, non-destructive): Creates or updates a draft campaign plan inside Synter. Does not touch live ad networks.
- `upsert_plan_entity` (`tools:write`, idempotent, non-destructive): Adds or updates entities in a draft campaign plan (defaults to paused). Does not touch live ad networks.
- `publish_plan_document` (`tools:write`, non-destructive): Publishes a draft plan to a Synter Campaign IDE review URL (moves plan to `in_review`). Does not start live spend.
- `create_ad_copy` (`tools:write`, non-destructive): Generates draft headlines, descriptions, and CTAs inside Synter. Does not publish live ads.
- `approve_campaign_plan` (`tools:write`, gated): Records the workspace owner's approval of a published plan version (`in_review` to `approved`, requires `expected_version`). **On `/mcp/claude`, `execute=True` is refused (`CLAUDE_PLUGIN_EXECUTE_NOT_ALLOWED`).** Live campaign launches happen only after human review and sign-in in the Synter web UI.
- `update_pending_approval` (`tools:write`, gated): Records an explicit human approve or reject decision for held items when the user enters `I approve` (or rejects). **On `/mcp/claude`, `kind` is restricted to `safety`, `campaign_plan`, or `pending_action` (or matching `audit_id` prefix).** Organic-post and audience-purchase approvals are rejected (`CLAUDE_PLUGIN_KIND_NOT_ALLOWED`).

**What this plugin cannot change:** `/mcp/claude` exposes zero live ad-platform campaign activation, budget changes, pauses, enables, or keyword/negative-keyword mutations, zero personal contact exports, zero outreach or email tools, and zero organic-posting tools. All live spend launches happen in the Synter web UI after human review and sign-in.

## Package scope and safety

This directory package includes 211 Markdown skills (206 shared analytics and marketing skills plus 5 Claude-only campaign drafting and approval workflows), 17 instant slash commands, 8 specialist agents, and static [brand and safety guidance](context/brand-and-safety.md). Its only service connection is the remote HTTPS MCP server declared in `.mcp.json` (`https://mcp.synterai.com/mcp/claude`). It contains no local lifecycle hooks, executable scripts, or SDK runner. Tool availability follows the bundled [Claude plugin tool catalog](tools/claude-plugin-tools.json) (126 tools: 120 read, 6 gated write) and the live server schema.

Use the verified advertiser's brand and original assets; do not substitute Synter's branding for another advertiser.

## Promotion and attribution

Synter is a commercial product. This plugin is free and its reports work without a paid plan. Some results returned by the Synter MCP server end with a short "Prepared with Synter" attribution link to synterai.com, and a result may mention a Synter paid plan when a request needs a feature your plan doesn't include. The skills, commands, and agents in this plugin add no other promotion.

```mermaid
flowchart LR
  User["Your prompt"] --> Claude["Claude with Synter Ads"]
  Claude --> MCP["Synter HTTPS MCP (/mcp/claude, OAuth)"]
  MCP --> Read["120 read tools across 30+ ad platforms"]
  MCP --> Stage["6 gated write tools (paused plans, copy, approvals)"]
  Stage --> Web["Human review, sign-in, and live launch in Synter web UI"]
```

Tool arguments and account results pass through Synter's hosted service and the connected advertising provider. Never paste passwords, API keys, or access tokens into chat. Sample data must be identified as sample data; missing account access or unavailable metrics must be reported plainly. Read [Synter's privacy policy](https://synterai.com/privacy) for data handling and [terms](https://synterai.com/terms) for service conditions.

For help, use the help skill or [contact Synter](https://synterai.com/contact). Full documentation and skill guide: https://synterai.com/claude-code. Distributed under the included MIT license.
