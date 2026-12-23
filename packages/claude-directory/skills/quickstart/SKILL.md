---
name: quickstart
description: Sign in through OAuth, confirm the workspace, run a first ad report, or run an instant zero-connect website audit.
---

# Quickstart with Synter

1. Call `get_connection_status`. Complete the client's browser OAuth prompt if requested, then retry. If sign-in fails, reconnect from the client's plugin settings. Never ask for credentials in chat.
2. Call `list_connected_accounts` and show the workspace, platform, account name, and account ID.
3. If no ad accounts are connected yet, offer two immediate paths so the user gets value on the first turn:
   - **Zero-connect instant audit (20 seconds):** Ask for the user's website URL and run `get_public_ad_library` (active competitor and brand ads), `audit_llm_crawler_readiness` (AI search visibility), and `research_campaign_opportunity` (channel and keyword opportunities).
   - **Connect an ad account (1 click):** Call `get_connect_link` (or use the **connect** skill) for Google Ads, Meta, LinkedIn, Microsoft Ads, Reddit, TikTok, X, or StackAdapt.
4. For connected GA4 accounts, use `ga4_get_properties`, then `ga4_get_report` with the selected property and requested period. Use the tool's returned schema for parameters.
5. Offer a first live audit or report: **morning-audit** (60-second daily briefing), **wasted-spend-audit** (zero-conversion spend and search-term bleed), **kill-or-scale** (campaign decision matrix), **report** (last 7 or 30 days), **ecommerce-roas-audit**, **pixel-capi-auditor**, or **media-plan**. Do not claim access to accounts or data that the tools did not return.

The plugin connects to the hosted Synter MCP server over OAuth. Both Cursor and Claude use https://mcp.synterai.com/mcp/directory, the read-only endpoint. Both require a client that supports remote MCP and browser OAuth.

Reads do not require approval. This listing cannot change accounts or spend; recommend the change and let the account owner apply it in the platform. More help: **help** or https://synterai.com/contact.
