---
name: shopify-commerce-mcp
description: "Audit Shopify sales, product velocity, collections, and inventory status alongside paid media ROAS and MER via Synter MCP (read-only)."
---

# Shopify Commerce Intelligence (Read-Only MCP)

Ground paid media decisions in real Shopify orders, SKU velocity, and stock availability so ads never waste budget on out-of-stock or low-margin items. Read-only surface; store and campaign changes run in Shopify or the full Synter product at https://synterai.com/pricing.

## Workflow

1. Confirm workspace and store connection with `list_connected_accounts`.
2. Pull store-level net revenue and order volume via `shopify_get_sales_summary` over an explicit date window.
3. Inspect catalog and merchandising via `shopify_get_products`, `shopify_get_collections`, and `shopify_get_product_sales`.
4. Check stock risk using `shopify_get_inventory_status` to flag advertised SKUs nearing stockout.
5. Reconcile marketing efficiency ratio (MER) and platform ROAS via `get_paid_media_report` and `get_attribution`.

## Output Checklist

- Store identity and exact date range.
- Blended MER (total Shopify sales divided by total paid ad spend) alongside platform-reported ROAS.
- Top-converting hero SKUs vs low-stock or slow-moving inventory risks.
- Merchandising and budget reallocation recommendations handed off to the account owner.
