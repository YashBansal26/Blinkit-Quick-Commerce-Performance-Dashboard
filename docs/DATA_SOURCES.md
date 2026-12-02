# Data sources

All amounts are in Indian rupees (INR). "bn" means billion (1 bn = 100 crore). Fiscal years run April to March (FY27 = Apr 2026 to Mar 2027).

| File | Rows | Type | Source |
|------|------|------|--------|
| `blinkit_quarterly_performance.csv` | 18 | Official | Eternal Ltd, Q2FY27 financial data sheet (xlsx), sheet "A. Quarterly data", section "Quick commerce". https://b.zmtcdn.com/investor-relations/6ad8913ca7eaa_1792577852.xlsx (linked from https://www.eternal.com/investor-relations/results) |
| `blinkit_annual_financials.csv` | 4 | Official | Same file, sheet "B. Annual data", section "Quick commerce" |
| `blinkit_customer_growth.csv` | 18 | Official + derived | Average monthly transacting customers and orders from the quarterly sheet. Derived: net new customers, QoQ growth, orders per customer per month (= orders / customers / 3) |
| `blinkit_dark_store_growth.csv` | 18 | Official + derived | Store count and GOV/NOV per store per day from the quarterly sheet. Derived: net store additions, and an *estimate* of orders per store per day (= orders / 91 days / average of opening and closing store count) |
| `competitor_performance.csv` | 206 | Official / filings | Blinkit rows from the Eternal sheet. Swiggy Instamart rows from Swiggy Ltd KPI Book Q2FY27 (xlsx), sheet "Quarterly numbers", section "Quick Commerce": https://www.swiggy.com/corporate/wp-content/uploads/2026/10/KPI-Book_Q2FY27.xlsx. Zepto rows (unlisted company) from its updated DRHP as reported by Outlook Business (10-Jun-2026) and FY23/FY24 RoC filings as reported by Business Today (14-Dec-2024). Each row carries its own source |
| `blinkit_product_catalog.csv` | 493 | Self-collected | blinkit.com category listing pages, collected 02-Dec-2026 from the default storefront (Gurugram, HR-NCR, no delivery address). Two products per subcategory |
| `blinkit_pricing.csv` | 493 | Self-collected | Selling price and MRP for the catalog products, same collection |
| `blinkit_subcategory_price_summary.csv` | 248 | Self-collected | Price statistics (count, in stock, min, median, average, max, discount) over **all 5,704 products** found across 248 subcategories on the same day. E-gift card subcategories are excluded |
| `simulated_orders.csv` | 36,495 | **Simulated** | Generated in Python. See below |
| `simulated_order_items.csv` | 147,334 | **Simulated** | Order lines using real products and prices from the catalog |
| `simulated_deliveries.csv` | 35,588 | **Simulated** | One row per delivered order |

## Metric definitions (from Eternal's glossary, summarised)

- **GOV (gross order value):** total value of orders including taxes, delivery and other customer fees, before discounts. Reported until Q1FY26.
- **NOV (net order value):** GOV minus all discounts. Reported from Q1FY24 (restated).
- **Revenue:** from Q2FY26, includes the full value of goods sold under the own-inventory model. Earlier quarters are marketplace revenue (commissions and fees). Not like-for-like.
- **Contribution / Adjusted EBITDA:** company-defined profitability measures. Adjusted EBITDA includes rent paid on leases from Q2FY23.
- **MTC:** average monthly transacting customers.
- Q1FY23 and Q2FY23 are unaudited MIS numbers from before Blinkit was consolidated into Eternal (10-Aug-2022).

## How the simulated data was calibrated

- **Volume:** one simulated order stands for 20,000 real orders. Monthly volume follows Blinkit's reported orders for Q1FY27 (331.0 mn) and Q2FY27 (398.9 mn), April to September 2026.
- **Basket value:** basket sizes were tuned so the average order value (about INR 528) matches the reported **net AOV of INR 518 to 525**.
- **Products and prices:** every order line uses a real product and its real blinkit.com selling price and MRP.
- **Customers:** about 1,850 simulated customers, giving roughly 3.6 orders per customer per month, in line with the reported figures.
- **Assumptions, not reported data:** the city mix, store IDs, order-hour pattern, weekend uplift, payment mix, a 2.5% cancellation rate, the delivery distance and time model, and customer ratings.
