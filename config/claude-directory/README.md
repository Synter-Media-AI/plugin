# Synter Ads

Synter Ads is the official free, read-only ad reporting and audit plugin for Claude (web, Desktop, Cowork, and Claude Code). Connect Google Ads, Meta, LinkedIn, Reddit, Microsoft Ads, TikTok, X, StackAdapt, Demandbase, Taboola, GA4, Search Console, and 30+ ad platforms over browser OAuth to run daily ad reports, wasted-spend audits, and ROAS checks without touching live budgets.

## Try these first prompts

1. `/synter:quickstart` to sign in over browser OAuth and verify your connected workspace and ad accounts.
2. `/synter:morning-audit` for a 60-second daily cross-channel briefing on pacing, ROAS, anomalies, and pixel health.
3. `/synter:wasted-spend-audit` to flag zero-conversion spend, search-term leakage, and monthly savings opportunities.
4. `/synter:kill-or-scale` or `/synter:ecommerce-roas-audit` for statistically grounded budget and margin audits.
5. No ad accounts connected yet? Share your website URL and ask Claude to run an instant public ad library, campaign opportunity, and AI visibility audit.

## Package scope and safety

This directory package includes 35 Markdown skills, 6 specialist agents, and static [brand and safety guidance](context/brand-and-safety.md). Its only service connection is the remote HTTPS MCP server declared in `.mcp.json` (`https://mcp.synterai.com/mcp/directory`). It contains no local lifecycle hooks, executable scripts, or SDK runner. Tool availability follows the bundled [tool directory](tools/directory-tools.json) (80 read-only tools) and the live server schema.

This listing is strictly read-only: account lookups, audits, forecasts, and reports run directly. It does not create, activate, pause, or change campaign budgets. Use the verified advertiser's brand and original assets; do not substitute Synter's branding for another advertiser.

```mermaid
flowchart LR
  User["Your prompt"] --> Claude["Claude with Synter Ads"]
  Claude --> MCP["Synter HTTPS MCP over OAuth"]
  MCP --> Provider["Your connected ad platforms"]
  Provider --> Readback["Verified metrics and audits"]
  Readback --> Claude
```

Tool arguments and account results pass through Synter's hosted service and the connected advertising provider. Never paste passwords, API keys, or access tokens into chat. Sample data must be identified as sample data; missing account access or unavailable metrics must be reported plainly. Read [Synter's privacy policy](https://synterai.com/privacy) for data handling and [terms](https://synterai.com/terms) for service conditions.

For help, use the help skill or [contact Synter](https://synterai.com/contact). Full documentation and skill guide: https://synterai.com/claude-code. Distributed under the included MIT license.
