# DAX measures

All measures live in the semantic model (`Blinkit_Quick-Commerce_Performance_Dashboard.SemanticModel/definition/tables/*.tmdl`), grouped by home table. Measures in the Design folder return colour codes used for conditional formatting.

Total: 136 measures.

## Annual

### Annual NOV (INR bn)

Format: `#,0.0`

```dax
SUM ( Annual[nov_inr_bn] )
```

### Annual Revenue (INR bn)

Format: `#,0.0`

```dax
SUM ( Annual[revenue_inr_bn] )
```

### Annual Adj EBITDA (INR bn)

Format: `#,0.00`

```dax
SUM ( Annual[adj_ebitda_inr_bn] )
```

### Annual Orders (mn)

Format: `#,0.0`

```dax
SUM ( Annual[orders_mn] )
```

## Competitors

### Metric Value

Folder: Competition · Format: `#,0.00`

```dax
SUM ( Competitors[value] )
```

### Qtr NOV (INR bn)

Folder: Competition · Format: `#,0.0`

```dax
CALCULATE ( [Metric Value], Competitors[metric] = "NOV", Competitors[period_type] = "Quarter" )
```

### Qtr GOV (INR bn)

Folder: Competition · Format: `#,0.0`

```dax
CALCULATE ( [Metric Value], Competitors[metric] = "GOV", Competitors[period_type] = "Quarter" )
```

### Qtr Adj EBITDA (INR bn)

Folder: Competition · Format: `#,0.00`

```dax
CALCULATE ( [Metric Value], Competitors[metric] = "Adjusted EBITDA", Competitors[period_type] = "Quarter" )
```

### Qtr Customers (mn)

Folder: Competition · Format: `#,0.0`

```dax
CALCULATE ( [Metric Value], Competitors[metric] = "Avg monthly transacting customers", Competitors[period_type] = "Quarter" )
```

### Qtr Dark Stores

Folder: Competition · Format: `#,0`

```dax
CALCULATE ( [Metric Value], Competitors[metric] = "Dark stores (end of period)", Competitors[period_type] = "Quarter" )
```

### Qtr Contribution (INR bn)

Folder: Competition · Format: `#,0.00`

```dax
CALCULATE ( [Metric Value], Competitors[metric] = "Contribution", Competitors[period_type] = "Quarter" )
```

### Comp Annual Revenue (INR bn)

Folder: Competition · Format: `#,0.0`

```dax
CALCULATE ( [Metric Value], Competitors[metric] = "Revenue", Competitors[period_type] = "Fiscal year" )
```

### Comp Annual Adj EBITDA (INR bn)

Folder: Competition · Format: `#,0.0`

```dax
CALCULATE ( [Metric Value], Competitors[metric] = "Adjusted EBITDA", Competitors[period_type] = "Fiscal year" )
```

### Adj EBITDA % of NOV (Qtr)

Folder: Competition · Format: `0.0%`

```dax
DIVIDE ( [Qtr Adj EBITDA (INR bn)], [Qtr NOV (INR bn)] )
```

### Blinkit NOV Share vs Instamart

Folder: Competition · Format: `0.0%`

```dax
VAR b = CALCULATE ( [Qtr NOV (INR bn)], Competitors[platform] = "Blinkit" ) VAR i = CALCULATE ( [Qtr NOV (INR bn)], Competitors[platform] = "Instamart" ) RETURN DIVIDE ( b, b + i )
```

### Latest Blinkit Share of Two-Company NOV

Folder: Competition · Format: `0.0%`

```dax
CALCULATE ( [Blinkit NOV Share vs Instamart], Competitors[period] = "Q2FY27" )
```

### Blinkit Stores vs Instamart (x)

Folder: Competition · Format: `0.0"x"`

```dax
DIVIDE ( CALCULATE ( [Qtr Dark Stores], Competitors[platform] = "Blinkit", Competitors[period] = "Q2FY27" ), CALCULATE ( [Qtr Dark Stores], Competitors[platform] = "Instamart", Competitors[period] = "Q2FY27" ) )
```

## CustomerGrowth

### Net New Customers (mn)

Format: `#,0.0`

```dax
SUM ( CustomerGrowth[net_new_mtc_mn] )
```

### Customer QoQ Growth %

Format: `0.0%`

```dax
DIVIDE ( SUM ( CustomerGrowth[qoq_growth_pct] ), 100 )
```

### Orders per Customer (monthly)

Format: `0.00`

```dax
AVERAGE ( CustomerGrowth[orders_per_mtc_per_month] )
```

### Color Net New Customers

Folder: Design

```dax
VAR cur = SELECTEDVALUE ( CustomerGrowth[quarter_index] ) VAR mx = CALCULATE ( MAX ( CustomerGrowth[quarter_index] ), ALLSELECTED ( CustomerGrowth ) ) RETURN IF ( [Net New Customers (mn)] < 0, "#D64545", IF ( cur = mx, "#0C831F", "#9CCBA4" ) )
```

## DarkStores

### Net Store Additions

Format: `#,0`

```dax
SUM ( DarkStores[net_store_additions] )
```

### Orders per Store per Day (est.)

Format: `#,0`

```dax
AVERAGE ( DarkStores[orders_per_store_per_day_est] )
```

### Stores Opened (selected period)

Format: `#,0`

```dax
SUM ( DarkStores[net_store_additions] )
```

### Color Store Additions

Folder: Design

```dax
VAR cur = SELECTEDVALUE ( DarkStores[quarter_index] ) VAR mx = CALCULATE ( MAX ( DarkStores[quarter_index] ), ALLSELECTED ( DarkStores ) ) RETURN IF ( [Net Store Additions] < 0, "#D64545", IF ( cur = mx, "#0C831F", "#9CCBA4" ) )
```

## Deliveries

### Avg Delivery Time (min)

Folder: Simulated delivery · Format: `0.0`

```dax
AVERAGE ( Deliveries[delivery_minutes] )
```

### % Delivered within 10 min

Folder: Simulated delivery · Format: `0.0%`

```dax
DIVIDE ( CALCULATE ( COUNTROWS ( Deliveries ), Deliveries[within_10_min] = "Yes" ), COUNTROWS ( Deliveries ) )
```

### % Delivered within 15 min

Folder: Simulated delivery · Format: `0.0%`

```dax
DIVIDE ( CALCULATE ( COUNTROWS ( Deliveries ), Deliveries[within_15_min] = "Yes" ), COUNTROWS ( Deliveries ) )
```

### Avg Customer Rating

Folder: Simulated delivery · Format: `0.00`

```dax
AVERAGE ( Deliveries[customer_rating] )
```

### Avg Distance (km)

Folder: Simulated delivery · Format: `0.00`

```dax
AVERAGE ( Deliveries[distance_km] )
```

### Total Deliveries

Folder: Simulated delivery · Format: `#,0`

```dax
COUNTROWS ( Deliveries )
```

### Median Delivery Time (min)

Folder: Simulated delivery · Format: `0.0`

```dax
MEDIAN ( Deliveries[delivery_minutes] )
```

### P90 Delivery Time (min)

Folder: Simulated delivery · Format: `0.0`

```dax
PERCENTILE.INC ( Deliveries[delivery_minutes], 0.9 )
```

### Avg Pick-Pack Time (min)

Folder: Simulated delivery · Format: `0.0`

```dax
AVERAGE ( Deliveries[pick_pack_minutes] )
```

## OrderItems

### Units Sold

Folder: Simulated orders · Format: `#,0`

```dax
SUM ( OrderItems[quantity] )
```

### Item Sales

Folder: Simulated orders · Format: `\₹#,0`

```dax
SUM ( OrderItems[line_value_inr] )
```

## Orders

### Total Orders

Folder: Simulated orders · Format: `#,0`

```dax
COUNTROWS ( Orders )
```

### Delivered Orders

Folder: Simulated orders · Format: `#,0`

```dax
CALCULATE ( COUNTROWS ( Orders ), Orders[order_status] = "Delivered" )
```

### Sales Value

Folder: Simulated orders · Format: `\₹#,0`

```dax
CALCULATE ( SUM ( Orders[order_value_inr] ), Orders[order_status] = "Delivered" )
```

### Avg Order Value

Folder: Simulated orders · Format: `\₹#,0`

```dax
DIVIDE ( [Sales Value], [Delivered Orders] )
```

### Cancellation Rate

Folder: Simulated orders · Format: `0.0%`

```dax
DIVIDE ( CALCULATE ( COUNTROWS ( Orders ), Orders[order_status] = "Cancelled" ), [Total Orders] )
```

### Customers

Folder: Simulated orders · Format: `#,0`

```dax
DISTINCTCOUNT ( Orders[customer_id] )
```

### Orders per Customer

Folder: Simulated orders · Format: `0.0`

```dax
DIVIDE ( [Total Orders], [Customers] )
```

### Discount vs MRP %

Folder: Simulated orders · Format: `0.0%`

```dax
DIVIDE ( SUM ( Orders[discount_vs_mrp_inr] ), SUM ( Orders[mrp_value_inr] ) )
```

### Avg Items per Order

Folder: Simulated orders · Format: `0.0`

```dax
AVERAGE ( Orders[units] )
```

### Sales MoM %

Folder: Simulated orders · Format: `0.0%`

```dax
VAR cur = [Sales Value] VAR prev = CALCULATE ( [Sales Value], DATEADD ( Calendar[Date], -1, MONTH ) ) RETURN DIVIDE ( cur - prev, prev )
```

### Cancelled Orders

Folder: Simulated orders · Format: `#,0`

```dax
CALCULATE ( COUNTROWS ( Orders ), Orders[order_status] = "Cancelled" )
```

### Peak Order Hour

Folder: Simulated orders

```dax
VAR t = TOPN ( 1, VALUES ( Orders[order_hour] ), [Total Orders], DESC ) RETURN FORMAT ( MAXX ( t, Orders[order_hour] ), "00" ) & ":00"
```

### Peak Hour Share

Folder: Simulated orders · Format: `0.0%`

```dax
VAR t = TOPN ( 1, VALUES ( Orders[order_hour] ), [Total Orders], DESC ) RETURN DIVIDE ( CALCULATE ( [Total Orders], t ), [Total Orders] )
```

### Title City Sales

Folder: Titles

```dax
"Delivered sales by city" & IF ( ISFILTERED ( Orders[city] ), " (filtered: " & CONCATENATEX ( VALUES ( Orders[city] ), Orders[city], ", " ) & ")", "" )
```

## Pricing

### Avg Selling Price

Folder: Pricing · Format: `\₹#,0`

```dax
AVERAGE ( Pricing[selling_price_inr] )
```

### Avg MRP

Folder: Pricing · Format: `\₹#,0`

```dax
AVERAGE ( Pricing[mrp_inr] )
```

### Discount % vs MRP

Folder: Pricing · Format: `0.0%`

```dax
DIVIDE ( SUM ( Pricing[discount_inr] ), SUM ( Pricing[mrp_inr] ) )
```

### % Products Discounted

Folder: Pricing · Format: `0.0%`

```dax
DIVIDE ( CALCULATE ( COUNTROWS ( Pricing ), Pricing[is_discounted] = "Yes" ), COUNTROWS ( Pricing ) )
```

### Sample Products Priced

Folder: Pricing · Format: `#,0`

```dax
COUNTROWS ( Pricing )
```

### Median Price per kg

Folder: Pricing · Format: `\₹#,0`

```dax
VAR n = CALCULATE ( COUNTROWS ( Pricing ), Pricing[base_unit] = "kg", KEEPFILTERS ( Products[category] IN { "Atta, Rice & Dal", "Oil, Ghee & Masala", "Dry Fruits & Cereals", "Dairy, Bread & Eggs", "Sauces & Spreads", "Bakery & Biscuits", "Chips & Namkeen", "Chicken, Meat & Fish", "Tea, Coffee & Milk Drinks", "Sweets & Chocolates", "Instant Food", "Ice Creams & More", "Vegetables & Fruits", "Drinks & Juices" } ) ) RETURN IF ( n >= 5, CALCULATE ( MEDIAN ( Pricing[price_per_kg_or_litre_inr] ), Pricing[base_unit] = "kg", KEEPFILTERS ( Products[category] IN { "Atta, Rice & Dal", "Oil, Ghee & Masala", "Dry Fruits & Cereals", "Dairy, Bread & Eggs", "Sauces & Spreads", "Bakery & Biscuits", "Chips & Namkeen", "Chicken, Meat & Fish", "Tea, Coffee & Milk Drinks", "Sweets & Chocolates", "Instant Food", "Ice Creams & More", "Vegetables & Fruits", "Drinks & Juices" } ) ) )
```

### Median Price per litre

Folder: Pricing · Format: `\₹#,0`

```dax
VAR n = CALCULATE ( COUNTROWS ( Pricing ), Pricing[base_unit] = "litre", KEEPFILTERS ( Products[category] IN { "Atta, Rice & Dal", "Oil, Ghee & Masala", "Dry Fruits & Cereals", "Dairy, Bread & Eggs", "Sauces & Spreads", "Bakery & Biscuits", "Chips & Namkeen", "Chicken, Meat & Fish", "Tea, Coffee & Milk Drinks", "Sweets & Chocolates", "Instant Food", "Ice Creams & More", "Vegetables & Fruits", "Drinks & Juices" } ) ) RETURN IF ( n >= 5, CALCULATE ( MEDIAN ( Pricing[price_per_kg_or_litre_inr] ), Pricing[base_unit] = "litre", KEEPFILTERS ( Products[category] IN { "Atta, Rice & Dal", "Oil, Ghee & Masala", "Dry Fruits & Cereals", "Dairy, Bread & Eggs", "Sauces & Spreads", "Bakery & Biscuits", "Chips & Namkeen", "Chicken, Meat & Fish", "Tea, Coffee & Milk Drinks", "Sweets & Chocolates", "Instant Food", "Ice Creams & More", "Vegetables & Fruits", "Drinks & Juices" } ) ) )
```

### Median Selling Price (sample)

Folder: Pricing · Format: `\₹#,0`

```dax
MEDIAN ( Pricing[selling_price_inr] )
```

## Products

### Products in Catalog

Folder: Catalog · Format: `#,0`

```dax
DISTINCTCOUNT ( Products[product_id] )
```

### Brands

Folder: Catalog · Format: `#,0`

```dax
DISTINCTCOUNT ( Products[brand] )
```

## Quarterly

### NOV (INR bn)

Folder: Official KPIs · Format: `#,0.0`

```dax
SUM ( Quarterly[nov_inr_bn] )
```

### GOV (INR bn)

Folder: Official KPIs · Format: `#,0.0`

```dax
SUM ( Quarterly[gov_inr_bn] )
```

### Revenue (INR bn)

Folder: Official KPIs · Format: `#,0.0`

```dax
SUM ( Quarterly[revenue_inr_bn] )
```

### Adj EBITDA (INR bn)

Folder: Official KPIs · Format: `#,0.00`

```dax
SUM ( Quarterly[adj_ebitda_inr_bn] )
```

### Contribution (INR bn)

Folder: Official KPIs · Format: `#,0.00`

```dax
SUM ( Quarterly[contribution_inr_bn] )
```

### Gross Profit (INR bn)

Folder: Official KPIs · Format: `#,0.00`

```dax
SUM ( Quarterly[gross_profit_inr_bn] )
```

### Orders (mn)

Folder: Official KPIs · Format: `#,0.0`

```dax
SUM ( Quarterly[orders_mn] )
```

### Avg Monthly Customers (mn)

Folder: Official KPIs · Format: `#,0.0`

```dax
SUM ( Quarterly[avg_mtc_mn] )
```

### Stores (end of period)

Folder: Official KPIs · Format: `#,0`

```dax
SUM ( Quarterly[stores_eop] )
```

### AOV (INR)

Folder: Official KPIs · Format: `#,0`

```dax
SUM ( Quarterly[aov_inr] )
```

### Net AOV (INR)

Folder: Official KPIs · Format: `#,0`

```dax
SUM ( Quarterly[net_aov_inr] )
```

### NOV per Store per Day (INR k)

Folder: Official KPIs · Format: `#,0`

```dax
SUM ( Quarterly[nov_per_store_day_inr_k] )
```

### Delivery Partners (k)

Folder: Official KPIs · Format: `#,0`

```dax
SUM ( Quarterly[avg_delivery_partners_k] )
```

### Adj EBITDA % of NOV

Folder: Ratios · Format: `0.0%`

```dax
DIVIDE ( [Adj EBITDA (INR bn)], [NOV (INR bn)] )
```

### Contribution % of NOV

Folder: Ratios · Format: `0.0%`

```dax
DIVIDE ( [Contribution (INR bn)], [NOV (INR bn)] )
```

### Gross Margin % of NOV

Folder: Ratios · Format: `0.0%`

```dax
DIVIDE ( [Gross Profit (INR bn)], [NOV (INR bn)] )
```

### Orders per Customer per Month

Folder: Ratios · Format: `0.00`

```dax
DIVIDE ( [Orders (mn)], [Avg Monthly Customers (mn)] * 3 )
```

### Latest Quarter

Folder: Latest

```dax
VAR mx = MAX ( Quarterly[quarter_index] ) RETURN CALCULATE ( SELECTEDVALUE ( Quarterly[quarter] ), REMOVEFILTERS ( Quarterly ), Quarterly[quarter_index] = mx )
```

### Latest NOV

Folder: Latest · Format: `#,0.0`

```dax
VAR mx = MAX ( Quarterly[quarter_index] ) RETURN CALCULATE ( [NOV (INR bn)], REMOVEFILTERS ( Quarterly ), Quarterly[quarter_index] = mx )
```

### Latest Revenue

Folder: Latest · Format: `#,0.0`

```dax
VAR mx = MAX ( Quarterly[quarter_index] ) RETURN CALCULATE ( [Revenue (INR bn)], REMOVEFILTERS ( Quarterly ), Quarterly[quarter_index] = mx )
```

### Latest Adj EBITDA

Folder: Latest · Format: `#,0.00`

```dax
VAR mx = MAX ( Quarterly[quarter_index] ) RETURN CALCULATE ( [Adj EBITDA (INR bn)], REMOVEFILTERS ( Quarterly ), Quarterly[quarter_index] = mx )
```

### Latest Orders

Folder: Latest · Format: `#,0.0`

```dax
VAR mx = MAX ( Quarterly[quarter_index] ) RETURN CALCULATE ( [Orders (mn)], REMOVEFILTERS ( Quarterly ), Quarterly[quarter_index] = mx )
```

### Latest Customers

Folder: Latest · Format: `#,0.0`

```dax
VAR mx = MAX ( Quarterly[quarter_index] ) RETURN CALCULATE ( [Avg Monthly Customers (mn)], REMOVEFILTERS ( Quarterly ), Quarterly[quarter_index] = mx )
```

### Latest Stores

Folder: Latest · Format: `#,0`

```dax
VAR mx = MAX ( Quarterly[quarter_index] ) RETURN CALCULATE ( [Stores (end of period)], REMOVEFILTERS ( Quarterly ), Quarterly[quarter_index] = mx )
```

### Latest Net AOV

Folder: Latest · Format: `#,0`

```dax
VAR mx = MAX ( Quarterly[quarter_index] ) RETURN CALCULATE ( [Net AOV (INR)], REMOVEFILTERS ( Quarterly ), Quarterly[quarter_index] = mx )
```

### NOV QoQ %

Folder: Latest · Format: `0.0%`

```dax
VAR mx = MAX ( Quarterly[quarter_index] ) VAR cur = CALCULATE ( [NOV (INR bn)], REMOVEFILTERS ( Quarterly ), Quarterly[quarter_index] = mx ) VAR prev = CALCULATE ( [NOV (INR bn)], REMOVEFILTERS ( Quarterly ), Quarterly[quarter_index] = mx - 1 ) RETURN DIVIDE ( cur - prev, prev )
```

### Orders YoY %

Folder: Latest · Format: `0.0%`

```dax
VAR mx = MAX ( Quarterly[quarter_index] ) VAR cur = CALCULATE ( [Orders (mn)], REMOVEFILTERS ( Quarterly ), Quarterly[quarter_index] = mx ) VAR prev = CALCULATE ( [Orders (mn)], REMOVEFILTERS ( Quarterly ), Quarterly[quarter_index] = mx - 4 ) RETURN DIVIDE ( cur - prev, prev )
```

### Stores Added (last 4 qtrs)

Folder: Latest · Format: `#,0`

```dax
VAR mx = MAX ( Quarterly[quarter_index] ) VAR cur = CALCULATE ( [Stores (end of period)], REMOVEFILTERS ( Quarterly ), Quarterly[quarter_index] = mx ) VAR prev = CALCULATE ( [Stores (end of period)], REMOVEFILTERS ( Quarterly ), Quarterly[quarter_index] = mx - 4 ) RETURN cur - prev
```

### Latest Delivery Partners (k)

Folder: Latest · Format: `#,0`

```dax
VAR mx = MAX ( Quarterly[quarter_index] ) RETURN CALCULATE ( [Delivery Partners (k)], REMOVEFILTERS ( Quarterly ), Quarterly[quarter_index] = mx )
```

### NOV per Store (Annualised, INR mn)

Folder: Latest · Format: `#,0.0`

```dax
DIVIDE ( [Latest NOV] * 4 * 1000, [Latest Stores] )
```

### NOV YoY %

Folder: Latest · Format: `0.0%`

```dax
VAR mx = MAX ( Quarterly[quarter_index] ) VAR cur = CALCULATE ( [NOV (INR bn)], REMOVEFILTERS ( Quarterly ), Quarterly[quarter_index] = mx ) VAR prev = CALCULATE ( [NOV (INR bn)], REMOVEFILTERS ( Quarterly ), Quarterly[quarter_index] = mx - 4 ) RETURN DIVIDE ( cur - prev, prev )
```

### Contribution per Order (INR)

Folder: Unit economics · Format: `#,0.0`

```dax
DIVIDE ( [Contribution (INR bn)] * 1000, [Orders (mn)] )
```

### Adj EBITDA per Order (INR)

Folder: Unit economics · Format: `#,0.0`

```dax
DIVIDE ( [Adj EBITDA (INR bn)] * 1000, [Orders (mn)] )
```

### Latest Contribution per Order

Folder: Latest · Format: `#,0.0`

```dax
VAR mx = MAX ( Quarterly[quarter_index] ) RETURN CALCULATE ( [Contribution per Order (INR)], REMOVEFILTERS ( Quarterly ), Quarterly[quarter_index] = mx )
```

### Latest Adj EBITDA per Order

Folder: Latest · Format: `#,0.0`

```dax
VAR mx = MAX ( Quarterly[quarter_index] ) RETURN CALCULATE ( [Adj EBITDA per Order (INR)], REMOVEFILTERS ( Quarterly ), Quarterly[quarter_index] = mx )
```

### Latest Adj EBITDA Margin

Folder: Latest · Format: `0.00%`

```dax
VAR mx = MAX ( Quarterly[quarter_index] ) RETURN CALCULATE ( [Adj EBITDA % of NOV], REMOVEFILTERS ( Quarterly ), Quarterly[quarter_index] = mx )
```

### Revenue QoQ %

Folder: QoQ / YoY · Format: `0.0%`

```dax
VAR mx = MAX ( Quarterly[quarter_index] ) VAR cur = CALCULATE ( [Revenue (INR bn)], REMOVEFILTERS ( Quarterly ), Quarterly[quarter_index] = mx ) VAR prev = CALCULATE ( [Revenue (INR bn)], REMOVEFILTERS ( Quarterly ), Quarterly[quarter_index] = mx - 1 ) RETURN DIVIDE ( cur - prev, prev )
```

### Orders QoQ %

Folder: QoQ / YoY · Format: `0.0%`

```dax
VAR mx = MAX ( Quarterly[quarter_index] ) VAR cur = CALCULATE ( [Orders (mn)], REMOVEFILTERS ( Quarterly ), Quarterly[quarter_index] = mx ) VAR prev = CALCULATE ( [Orders (mn)], REMOVEFILTERS ( Quarterly ), Quarterly[quarter_index] = mx - 1 ) RETURN DIVIDE ( cur - prev, prev )
```

### Customers QoQ %

Folder: QoQ / YoY · Format: `0.0%`

```dax
VAR mx = MAX ( Quarterly[quarter_index] ) VAR cur = CALCULATE ( [Avg Monthly Customers (mn)], REMOVEFILTERS ( Quarterly ), Quarterly[quarter_index] = mx ) VAR prev = CALCULATE ( [Avg Monthly Customers (mn)], REMOVEFILTERS ( Quarterly ), Quarterly[quarter_index] = mx - 1 ) RETURN DIVIDE ( cur - prev, prev )
```

### Stores QoQ %

Folder: QoQ / YoY · Format: `0.0%`

```dax
VAR mx = MAX ( Quarterly[quarter_index] ) VAR cur = CALCULATE ( [Stores (end of period)], REMOVEFILTERS ( Quarterly ), Quarterly[quarter_index] = mx ) VAR prev = CALCULATE ( [Stores (end of period)], REMOVEFILTERS ( Quarterly ), Quarterly[quarter_index] = mx - 1 ) RETURN DIVIDE ( cur - prev, prev )
```

### Adj EBITDA QoQ Change (INR bn)

Folder: QoQ / YoY · Format: `+#,0.00;-#,0.00;0.00`

```dax
VAR mx = MAX ( Quarterly[quarter_index] ) VAR cur = CALCULATE ( [Adj EBITDA (INR bn)], REMOVEFILTERS ( Quarterly ), Quarterly[quarter_index] = mx ) VAR prev = CALCULATE ( [Adj EBITDA (INR bn)], REMOVEFILTERS ( Quarterly ), Quarterly[quarter_index] = mx - 1 ) RETURN IF ( NOT ISBLANK ( prev ), cur - prev )
```

### Stores YoY %

Folder: QoQ / YoY · Format: `0.0%`

```dax
VAR mx = MAX ( Quarterly[quarter_index] ) VAR cur = CALCULATE ( [Stores (end of period)], REMOVEFILTERS ( Quarterly ), Quarterly[quarter_index] = mx ) VAR prev = CALCULATE ( [Stores (end of period)], REMOVEFILTERS ( Quarterly ), Quarterly[quarter_index] = mx - 4 ) RETURN DIVIDE ( cur - prev, prev )
```

### Customers YoY %

Folder: QoQ / YoY · Format: `0.0%`

```dax
VAR mx = MAX ( Quarterly[quarter_index] ) VAR cur = CALCULATE ( [Avg Monthly Customers (mn)], REMOVEFILTERS ( Quarterly ), Quarterly[quarter_index] = mx ) VAR prev = CALCULATE ( [Avg Monthly Customers (mn)], REMOVEFILTERS ( Quarterly ), Quarterly[quarter_index] = mx - 4 ) RETURN DIVIDE ( cur - prev, prev )
```

### Contribution per Order YoY Change (INR)

Folder: QoQ / YoY · Format: `+#,0.0;-#,0.0;0.0`

```dax
VAR mx = MAX ( Quarterly[quarter_index] ) VAR cur = CALCULATE ( [Contribution per Order (INR)], REMOVEFILTERS ( Quarterly ), Quarterly[quarter_index] = mx ) VAR prev = CALCULATE ( [Contribution per Order (INR)], REMOVEFILTERS ( Quarterly ), Quarterly[quarter_index] = mx - 4 ) RETURN IF ( NOT ISBLANK ( prev ), cur - prev )
```

### Revenue Basis Note

Folder: Notes

```dax
VAR mx = MAX ( Quarterly[quarter_index] ) RETURN IF ( mx >= 14, "Revenue from Q2FY26 includes the full value of goods sold (own-inventory model), so revenue growth is not like-for-like. Use NOV growth for comparisons.", "Revenue is commission-based in this range (pre own-inventory model)." )
```

### Selected Range

Folder: Titles

```dax
VAR mn = MIN ( Quarterly[quarter_index] ) VAR mx = MAX ( Quarterly[quarter_index] ) RETURN CALCULATE ( MIN ( Quarterly[quarter] ), REMOVEFILTERS ( Quarterly ), Quarterly[quarter_index] = mn ) & " to " & CALCULATE ( MIN ( Quarterly[quarter] ), REMOVEFILTERS ( Quarterly ), Quarterly[quarter_index] = mx )
```

### Title NOV

Folder: Titles

```dax
"Net order value (INR bn) and YoY growth, " & [Selected Range]
```

### Title EBITDA

Folder: Titles

```dax
"Adjusted EBITDA (INR bn), " & [Selected Range]
```

### Title Orders

Folder: Titles

```dax
"Orders per quarter (mn), " & [Selected Range]
```

### Title Customers

Folder: Titles

```dax
"Avg monthly transacting customers (mn), " & [Selected Range]
```

### Title Stores

Folder: Titles

```dax
"Dark stores at quarter end, " & [Selected Range]
```

### Title Margins

Folder: Titles

```dax
"Margins as % of NOV, " & [Selected Range]
```

### Title Per Order

Folder: Titles

```dax
"Contribution and Adj EBITDA per order (INR), " & [Selected Range]
```

### Title Growth Race

Folder: Titles

```dax
"YoY growth: stores vs orders vs customers, " & [Selected Range]
```

### Color Latest Quarter

Folder: Design

```dax
VAR cur = SELECTEDVALUE ( Quarterly[quarter_index] ) VAR mx = CALCULATE ( MAX ( Quarterly[quarter_index] ), ALLSELECTED ( Quarterly ) ) RETURN IF ( 0 < 0, "#D64545", IF ( cur = mx, "#0C831F", "#9CCBA4" ) )
```

### Color Adj EBITDA

Folder: Design

```dax
VAR cur = SELECTEDVALUE ( Quarterly[quarter_index] ) VAR mx = CALCULATE ( MAX ( Quarterly[quarter_index] ), ALLSELECTED ( Quarterly ) ) RETURN IF ( [Adj EBITDA (INR bn)] < 0, "#D64545", IF ( cur = mx, "#0C831F", "#9CCBA4" ) )
```

## Sources

### Datasets

Folder: Sources · Format: `#,0`

```dax
COUNTROWS ( Sources )
```

### Rows in Model

Folder: Sources · Format: `#,0`

```dax
SUM ( Sources[rows] )
```

## SubcategoryPrices

### Products Scraped

Folder: Pricing · Format: `#,0`

```dax
SUM ( SubcategoryPrices[products_listed] )
```

### Subcategories

Folder: Pricing · Format: `#,0`

```dax
COUNTROWS ( SubcategoryPrices )
```

### In-Stock Rate

Folder: Pricing · Format: `0.0%`

```dax
DIVIDE ( SUM ( SubcategoryPrices[products_in_stock] ), SUM ( SubcategoryPrices[products_listed] ) )
```

### Typical Price (median)

Folder: Pricing · Format: `\₹#,0`

```dax
MEDIAN ( SubcategoryPrices[median_price_inr] )
```

### Share Discounted

Folder: Pricing · Format: `0.0%`

```dax
DIVIDE ( SUM ( SubcategoryPrices[products_discounted] ), SUM ( SubcategoryPrices[products_listed] ) )
```

### Avg Listed Price

Folder: Pricing · Format: `\₹#,0`

```dax
DIVIDE ( SUMX ( SubcategoryPrices, SubcategoryPrices[avg_price_inr] * SubcategoryPrices[products_listed] ), SUM ( SubcategoryPrices[products_listed] ) )
```

### Avg Discount (when discounted)

Folder: Pricing · Format: `0.0%`

```dax
DIVIDE ( SUMX ( SubcategoryPrices, SubcategoryPrices[avg_discount_pct_when_discounted] * SubcategoryPrices[products_discounted] ), SUM ( SubcategoryPrices[products_discounted] ) ) / 100
```

## WhatIf Orders

### WI Orders

Folder: What-if · Format: `#,0`

```dax
SELECTEDVALUE ( 'WhatIf Orders'[Quarterly Orders (mn)], 300 )
```

### WI Net AOV

Folder: What-if · Format: `\₹#,0`

```dax
SELECTEDVALUE ( 'WhatIf AOV'[Net AOV (INR)], 530 )
```

### WI Margin

Folder: What-if · Format: `0.0%`

```dax
SELECTEDVALUE ( 'WhatIf Margin'[Adj EBITDA Margin], 0.02 )
```

### Projected NOV (INR bn)

Folder: What-if · Format: `#,0.0`

```dax
[WI Orders] * [WI Net AOV] / 1000
```

### Projected NOV (INR crore)

Folder: What-if · Format: `#,0`

```dax
[WI Orders] * [WI Net AOV] / 10
```

### Projected Adj EBITDA (INR bn)

Folder: What-if · Format: `#,0.00`

```dax
[Projected NOV (INR bn)] * [WI Margin]
```

### Projected Adj EBITDA (INR crore)

Folder: What-if · Format: `#,0`

```dax
[Projected NOV (INR crore)] * [WI Margin]
```

### Projected Annual NOV (INR bn)

Folder: What-if · Format: `#,0`

```dax
[Projected NOV (INR bn)] * 4
```

### Projected NOV vs Latest Actual

Folder: What-if · Format: `+0.0%;-0.0%;0.0%`

```dax
VAR a = CALCULATE ( [Latest NOV], REMOVEFILTERS ( Quarterly ) ) RETURN DIVIDE ( [Projected NOV (INR bn)] - a, a )
```

### Actual Latest NOV (INR bn)

Folder: What-if · Format: `#,0.0`

```dax
CALCULATE ( [Latest NOV], REMOVEFILTERS ( Quarterly ) )
```

### Actual Latest Adj EBITDA (INR bn)

Folder: What-if · Format: `#,0.00`

```dax
CALCULATE ( [Latest Adj EBITDA], REMOVEFILTERS ( Quarterly ) )
```
