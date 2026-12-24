---
name: connect
description: Connect ad accounts and GA4 through the Synter browser flow and verify the selected workspace.
---

# Connect accounts

Use `get_connection_status` and `list_connected_accounts` to identify the workspace and existing accounts. Report the platform, account name, and account ID.

Call `get_connect_link` for the required platform or GA4 account so the user can complete browser OAuth directly. Afterward, re-run `list_connected_accounts` and `verify_platform_accounts`. For GA4, confirm access with `ga4_get_properties`. Use `get_pixel_health` for the available tracking diagnostics; do not treat account access as proof of a working conversion event.

If access fails, confirm the selected workspace and the connected user's platform permissions. Reconnect through browser OAuth when needed. Never collect private sign-in details or authorization codes in chat. For accounts that need provisioning help, direct the user to Synter support via the listing links.

Confirm the workspace again before any action. Keep account IDs, audiences, tracking, destinations, and account access scoped to that workspace.
