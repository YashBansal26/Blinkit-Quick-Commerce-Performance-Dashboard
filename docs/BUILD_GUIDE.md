# Build guide

How the project was built, so you can explain it in an interview or rebuild it from scratch.

## 1. Data collection

1. **Official KPIs:** downloaded Eternal Ltd's quarterly financial data sheet (xlsx) from its Investor Relations "Results" page. Copied the "Quick commerce" block (18 quarters) and the annual block into tidy CSVs, one row per period.
2. **Competitors:** downloaded Swiggy's KPI Book and took the Instamart block. Zepto is unlisted, so its annual revenue, loss and adjusted EBITDA come from its DRHP and RoC filings as reported in the press. Saved in a *long* format (`company, platform, period, metric, value, unit, source`) so one visual can compare any metric across companies.
3. **Products and prices:** visited each blinkit.com category and subcategory page and read the product name, brand, pack size, selling price, MRP and stock flag. Stored the date and storefront location on every row.
4. **Simulation:** used Python to generate orders, order lines and deliveries, calibrated to the official order volume and net AOV (see DATA_SOURCES.md).

## 2. Power Query (M)

All tables load from the `Data` folder through one text parameter, so the project is portable:

```m
DataFolder = "C:\...\Blinkit Sales Analysis\Data\" meta [IsParameterQuery = true, Type = "Text", IsParameterQueryRequired = true]
```

Each table follows the same pattern:

```m
let
    Source = Csv.Document(File.Contents(DataFolder & "blinkit_quarterly_performance.csv"),
                          [Delimiter = ",", Encoding = 65001, QuoteStyle = QuoteStyle.Csv]),
    #"Promoted Headers" = Table.PromoteHeaders(Source, [PromoteAllScalars = true]),
    #"Changed Type" = Table.TransformColumnTypes(#"Promoted Headers",
        {{"quarter", type text}, {"quarter_index", Int64.Type}, {"nov_inr_bn", type number}, ...}, "en-US")
in
    #"Changed Type"
```

The `Deliveries` query adds a delivery-time bucket and a sort key:

```m
#"Added Columns" = Table.AddColumn(#"Changed Type", "delivery_time_bucket",
    each if [delivery_minutes] <= 6 then "0-6 min" else if [delivery_minutes] <= 8 then "6-8 min"
    else if [delivery_minutes] <= 10 then "8-10 min" else if [delivery_minutes] <= 12 then "10-12 min"
    else if [delivery_minutes] <= 15 then "12-15 min" else "15+ min", type text),
#"Added Order" = Table.AddColumn(#"Added Columns", "delivery_bucket_order", each ..., Int64.Type)
```

Using the `"en-US"` culture in `TransformColumnTypes` makes sure decimals and ISO dates parse correctly on any regional setting (the laptop uses en-IN).

## 3. Data model

- **Calendar** (DAX calculated table, Apr to Sep 2026) marked as a date table and related to `Orders[order_date]`.
- `OrderItems[order_id]` → `Orders[order_id]` (many to one)
- `Deliveries[order_id]` → `Orders[order_id]` (many to one)
- `OrderItems[product_id]` → `Products[product_id]` (many to one)
- `Pricing[product_id]` ↔ `Products[product_id]` (one to one)
- Official tables are standalone. `quarter` sorts by `quarter_index`, `period` by `period_end_date`, `Month` by `MonthNo`.
- Implicit measures are turned off, so every number on the report comes from an explicit DAX measure.

## 4. Key DAX patterns

**Latest value in the selected range.** Cards stay correct whatever the fiscal-year slicer selects:

```DAX
Latest NOV =
VAR mx = MAX ( Quarterly[quarter_index] )
RETURN CALCULATE ( [NOV (INR bn)], REMOVEFILTERS ( Quarterly ), Quarterly[quarter_index] = mx )
```

**Year-over-year growth** on a quarter index (4 quarters back):

```DAX
NOV YoY % =
VAR mx = MAX ( Quarterly[quarter_index] )
VAR cur = CALCULATE ( [NOV (INR bn)], REMOVEFILTERS ( Quarterly ), Quarterly[quarter_index] = mx )
VAR prev = CALCULATE ( [NOV (INR bn)], REMOVEFILTERS ( Quarterly ), Quarterly[quarter_index] = mx - 4 )
RETURN DIVIDE ( cur - prev, prev )
```

**Metric picker on a long table:**

```DAX
Qtr NOV (INR bn) = CALCULATE ( [Metric Value], Competitors[metric] = "NOV", Competitors[period_type] = "Quarter" )
```

**Weighted average** (avoid averaging averages):

```DAX
Avg Listed Price =
DIVIDE ( SUMX ( SubcategoryPrices, SubcategoryPrices[avg_price_inr] * SubcategoryPrices[products_listed] ),
         SUM ( SubcategoryPrices[products_listed] ) )
```

The full list is in `DAX_MEASURES.md`.

## 5. Report design

- 1280 x 720 pages, a custom theme in Blinkit green (#0C831F) and yellow (#F8CB46), white cards on a light background.
- Each page has a header that states the data source. The simulated page carries a yellow **SIMULATED DATA** badge.
- Slicers: fiscal year (official pages), platform (competition), category (pricing), city (operations).

## 6. Rebuilding manually (if you want to practise)

1. **Get data > Text/CSV** for each file in `Data/`. In Power Query, set column types as above.
2. Create the `DataFolder` parameter (**Manage parameters**) and replace hard-coded paths with `DataFolder & "file.csv"`.
3. **New table:** `Calendar = ADDCOLUMNS ( CALENDAR ( DATE(2026,4,1), DATE(2026,9,30) ), "Month", FORMAT([Date],"mmm yyyy"), "MonthNo", YEAR([Date])*100+MONTH([Date]) )`, then **Mark as date table**.
4. Create the relationships in Model view. Set **Sort by column** for quarter, period and month.
5. Add the measures from `DAX_MEASURES.md`.
6. Build the six pages, following the layout in the .pbix.

## 7. Updating with a new quarter

Add a row to `blinkit_quarterly_performance.csv` (and the competitor file) from the next Eternal and Swiggy data sheets, then click **Refresh**. All "Latest" cards and YoY measures pick up the new quarter automatically.
