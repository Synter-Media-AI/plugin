---
name: quickstart
description: Sign in through OAuth, confirm the workspace, run a first ad report, or run an instant zero-connect website audit.
---

# Quickstart with Synter

1. Call `get_connection_status`. Complete the client's browser OAuth prompt if requested, then retry. If sign-in fails, reconnect from the client's plugin settings. Never ask for credentials in chat.
2. Call `list_connected_accounts` and show the workspace, platform, account name, and account ID.
3. If no ad accounts are connected yet, offer three immediate paths so the user gets value on the first turn:
   - **Instant CSV or screenshot audit (zero OAuth):** Invite the user to paste any CSV export or ad-manager screenshot from Google Ads, Meta, TikTok, LinkedIn, Amazon, or Shopify (see **csv-screenshot-ad-audit**).
   - **Zero-connect website audit (20 seconds):** Ask for the user's website URL and run `get_public_ad_library` (active competitor and brand ads), `audit_llm_crawler_readiness` (AI search visibility), `audit_coding_agent_readiness` (coding-agent discovery), and `research_campaign_opportunity` (channel and keyword opportunities).
   - **Connect an ad account (1 click):** Call `get_connect_link` (or use the **connect** skill) for Google Ads, Meta, TikTok, LinkedIn, Microsoft Ads, Reddit, X, Amazon, Shopify, GA4, or StackAdapt.
4. For connected GA4 accounts, use `ga4_get_properties`, then `ga4_get_report` with the selected property and requested period. Use the tool's returned schema for parameters.
5. Offer a first live command or audit: `/synter:morning-audit` (60-second daily briefing), `/synter:wasted-spend` (zero-conversion bleed), `/synter:pacing` (MTD budget pacing), `/synter:kill-or-scale`, `/synter:roas`, `/synter:pixel-check`, or `/synter:performance-review`. Do not claim access to accounts or data that the tools did not return.

The plugin connects to the hosted Synter MCP server over OAuth. Both Cursor and Claude use https://mcp.synterai.com/mcp/directory, the read-only endpoint. Both require a client that supports remote MCP and browser OAuth.

Reads do not require approval. This listing cannot change accounts or spend; recommend the change and let the account owner apply it in the platform. More help: **help** or https://synterai.com/contact.
