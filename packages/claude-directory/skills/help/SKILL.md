---
name: help
description: Explain the bundled skills, supported MCP tools, OAuth setup, write gates, and support options.
---

# Synter help

This plugin connects to Synter's hosted advertising service at `https://mcp.synterai.com/mcp/claude` over browser OAuth. Use **quickstart** to sign in and verify connected accounts.

Use instant analytics commands (`/synter:morning-audit`, `/synter:wasted-spend`, `/synter:pacing`, `/synter:performance-review`, `/synter:kill-or-scale`, `/synter:pixel-check`, `/synter:roas`, `/synter:search-terms`, `/synter:ads-drop`, `/synter:competitor-spy`, `/synter:media-plan`, `/synter:weekly-digest`), campaign drafting and approval workflows (`/synter:draft-campaign`, `/synter:launch-campaign`, `/synter:fix-wasted-spend`, `/synter:scale-winner`, `/synter:approvals`), or any of the 211 bundled skills. Read [brand and safety guidance](../../context/brand-and-safety.md) before using account data.

This directory package uses static instructions and the declared remote MCP connection. Tool availability follows the bundled [Claude plugin tool catalog](../../tools/claude-plugin-tools.json) (126 tools: 120 read tools plus 6 approval-gated planning, draft-copy, and approval tools) and the live server schema. Drafting, staging, preflight, and non-executing approvals happen in Claude; launching live spend, changing live budgets, pausing or enabling campaigns, and adding live keywords or negatives happen only after human review and sign-in in the Synter web UI.

Confirm the workspace and account, and verify results against returned tool data before claiming completion.

[Privacy](https://synterai.com/privacy) · [Support](https://synterai.com/contact)
