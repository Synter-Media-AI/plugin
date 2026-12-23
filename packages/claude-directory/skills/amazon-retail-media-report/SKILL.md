---
name: amazon-retail-media-report
description: "Build a cross-network retail media and commerce advertising report across Amazon Ads, Amazon DSP, Walmart Connect, Instacart, Target Roundel, Criteo, Home Depot, eBay Ads, and Shopify store sales. Use when a user asks for an Amazon ACOS, TACoS, or multi-retailer ad report."
---

# Amazon & Retail Media Report

Unify retail media spend, ACOS, ROAS, and commerce sales across Amazon and every major retail network in one clean margin-aware report. Reads only; bid edits, keyword negatives, and budget shifts happen in each retailer console or the full Synter product at https://synterai.com.

## 1. Confirm connected retail media accounts

Call `list_connected_accounts` and confirm **Platform**, **Account Name**, and **Account ID**. State plainly which retail networks are connected and which are not; offer `get_connect_link` for missing connections.

No retail account connected yet? Paste an Amazon Ads, Walmart Connect, or Instacart CSV export or screenshot for an instant ACOS and margin audit (see **csv-screenshot-ad-audit**).

Ask for product gross margin percentage if not provided so break-even ACOS (`gross margin %`) is accurate.

## 2. Pull retail media performance across connected networks

Pull aligned 7-day, 30-day, and prior-period windows:

- **Amazon Ads and Amazon DSP:** `pull_amazon_ads_performance` (Sponsored Products, Sponsored Brands, Sponsored Display) and `pull_amazon_dsp_performance` (upper-funnel and retargeting DSP).
- **Major retail media networks (where connected):** `pull_walmart_ads_performance`, `pull_instacart_ads_performance`, `pull_target_roundel_performance`, `pull_criteo_ads_performance`, and `pull_home_depot_ads_performance`.
- **Marketplace, affiliate, and DTC cross-check (where connected):** `ebay_ads_get_campaigns`, `ebay_ads_get_performance`, `impact_get_campaigns`, `impact_get_performance`, `shopify_get_sales_summary`, `shopify_get_product_sales`, and `shopify_get_inventory_status`.
- **Portfolio rollup and spend truth:** `get_paid_media_report`, `get_account_spend_summary`, and `get_spend_reconciliation`.

## 3. Evaluate unit economics and retail efficiency

Calculate for every connected retail network:

- **ACOS** = `(ad spend / ad-attributed sales) * 100`. Compare directly against **Break-even ACOS** (`gross margin %`).
- **ROAS** = `ad-attributed sales / ad spend`.
- **TACoS** (when total retail sales are supplied by the user) = `(ad spend / total channel sales) * 100` to measure whether ads are building organic rank or cannibalizing existing demand.
- **Inventory protection:** Flag low-stock or out-of-stock SKUs (`shopify_get_inventory_status` or user-supplied stock alerts) so ad budget is not pushed into items that cannot fulfill.

## 4. Deliver the retail media scorecard

Present:

1. **Cross-retailer table:** Network, Account Name, Account ID, Spend, Attributed Sales, ACOS vs Break-even ACOS, ROAS, Orders, and Status.
2. **Upper-funnel vs lower-funnel split:** Separate Amazon DSP and display awareness from Sponsored Search capture so upper-funnel spend is judged fairly.
3. **Prioritized read-only actions:** Budget reallocations toward highest-margin retail networks, high-ACOS trims, and SKU coverage fixes for the owner to apply in each retail console or in the full Synter product at https://synterai.com.

## Rules

- Never guess product gross margin or total non-ad retail sales; ask when needed for break-even ACOS or TACoS.
- Report disconnected retail networks plainly instead of assuming zero spend.
- Cite exact Platform, Account Name, and Account ID on every line.
