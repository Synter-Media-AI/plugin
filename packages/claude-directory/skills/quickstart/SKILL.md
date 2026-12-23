---
name: quickstart
description: Get a first useful answer from Synter in under a minute, with or without an account. Offers a pasted export, the sample account, or browser sign-in for live data.
---

# Get started with Synter

No account is needed to start. Offer three ways in and let the user pick; default to the first one that is available.

1. **Paste or attach an export.** Any campaign CSV from Google Ads, Meta, LinkedIn, or another ad platform. Follow the **try** skill to analyze it. Nothing is sent to Synter in this mode.
2. **Explore the sample account.** Use the labeled Northwind Outdoor sample in the **try** skill and run a first report on it. Mark every result as SAMPLE DATA.
3. **Connect live accounts.** For fresh numbers across connected platforms, sign in through the client's browser OAuth prompt (see below).

Then offer a first task: a **report**, an **anomaly-detector** check, a **negative-keywords** review, a **media-plan**, or a **platform-benchmarks** comparison. Strategy and creative skills (**media-plan**, **utm-builder**, **video-ad-scriptwriter**, **ugc-creative-brief**, **ad-policy-compliance**) need no account data at all.

## Live data (optional)

1. Call `get_connection_status`. If the client shows a browser OAuth prompt, the user completes it and you retry. If tools are unavailable or sign-in fails, say so in one line and continue with option 1 or 2; do not stop the session. Never ask for credentials in chat.
2. Call `list_connected_accounts` and show the workspace, platform, account name, and account ID. If an account is missing, use the **connect** skill.
3. For connected GA4 accounts, use `ga4_get_properties`, then `ga4_get_report` with the selected property and requested period. Use the tool's returned schema for parameters.

Do not claim access to accounts or data that the tools did not return.

The plugin connects to the hosted Synter MCP server over OAuth at https://mcp.synterai.com/mcp/directory, the read-only endpoint, in clients that support remote MCP and browser OAuth.

Reads do not require approval. This listing cannot change accounts or spend; recommend the change and let the account owner apply it in the platform. More help: **help** or https://synterai.com/contact.
