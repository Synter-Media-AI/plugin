# Synter Ads

Synter Ads is the official free, read-only PPC and marketing analytics plugin for Claude (web, Desktop, Cowork, and Claude Code). Connect Google Ads, Meta Ads, TikTok, LinkedIn, Reddit, X, Microsoft Ads, Amazon Ads, ChatGPT/OpenAI Ads, StackAdapt, Vibe, Demandbase, Taboola, GA4, Shopify, Search Console, and 30+ ad platforms over browser OAuth to run daily ad reports, wasted-spend audits, and ROAS checks without touching live budgets.

## Try these first prompts

1. `/synter:quickstart` to sign in over browser OAuth and verify your connected workspace and ad accounts.
2. `/synter:morning-audit` for a 60-second daily cross-channel briefing on pacing, ROAS, anomalies, and pixel health.
3. `/synter:wasted-spend` or `/synter:pacing` to spot zero-conversion spend, search-term leakage, and MTD budget drift.
4. `/synter:kill-or-scale`, `/synter:roas`, or `/synter:ads-drop` for statistically grounded campaign verdicts, Shopify/GA4 MER audits, and drop triage.
5. No ad accounts connected yet? Paste any CSV export or ad-manager screenshot for an instant audit (`/synter:csv-screenshot-ad-audit`), or share your website address for an instant public ad library, campaign opportunity, and AI visibility check.

## Promotion and attribution

Synter is a commercial product. This plugin is free and its reports work without a paid plan. Some results returned by the remote MCP server end with a short Prepared with Synter attribution note, and a result may mention a paid plan when a request needs a feature your plan does not include. The skills, commands, and specialist workflows in this plugin add no other promotion.

## Package scope and safety

This directory package includes 50 Markdown skills, 12 instant slash commands, 8 specialist workflows, and the bundled brand and safety guidance. Its only service connection is the hosted MCP server declared in the remote MCP configuration. It contains no local automation triggers, local code, or local runner. Tool availability follows the bundled tool catalog (120 read-only tools) and the live server schema.

This listing is strictly read-only: account lookups, audits, forecasts, and reports run directly. It does not create, activate, pause, or change campaign budgets. Use the verified advertiser's brand and original assets; do not substitute Synter's branding for another advertiser.

Data flow: Your prompt goes to Claude with Synter Ads, which calls the Synter remote MCP server over OAuth to read your connected ad platforms and return verified metrics and audits.

Tool arguments and account results pass through Synter's hosted service and the connected advertising provider. Never paste private sign-in details into chat. Sample data must be identified as sample data; missing account access or unavailable metrics must be reported plainly. Review Synter's privacy policy and terms via the listing links for data handling and service conditions.

For help, use the help skill or contact Synter through the listing support link. Distributed under the included MIT license.
