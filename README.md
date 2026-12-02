# Blinkit Quick-Commerce Performance Dashboard (Power BI)

![Executive Overview](screenshots/01_executive_overview.jpg)

An end-to-end Power BI project on **Blinkit**, India's largest quick commerce platform (owned by Eternal Ltd, formerly Zomato). Instead of the widely used 8,523-row "BlinkIT Grocery Data" practice file, this project uses a **self-built, multi-source dataset**:

- **Official financials and KPIs** from Eternal Ltd's investor data sheet (18 quarters, Q1FY23 to Q2FY27)
- **Competitor benchmarks** from Swiggy's KPI Book (Instamart) and Zepto's regulatory filings
- **Product and price data collected from blinkit.com** (5,704 products across 248 subcategories, 02-Dec-2026)
- **Simulated order and delivery data**, calibrated to the reported order volume and net average order value, and labelled `SIMULATED` on every row

## Dashboard pages

| # | Page | What it answers | Data |
|---|------|-----------------|------|
| 1 | Executive Overview | How big is Blinkit, how fast is it growing, and is it profitable? | Official |
| 2 | Growth & Unit Economics | How did order value, margins and revenue evolve? | Official |
| 3 | Dark Stores & Customers | How fast is the store network and customer base growing, and how productive are stores? | Official (some derived) |
| 4 | Competition | How does Blinkit compare with Swiggy Instamart and Zepto? | Official / filings |
| 5 | Pricing & Catalog | What does Blinkit sell, at what prices and discounts? | Self-collected |
| 6 | Orders & Delivery (Simulated) | What do daily operations look like: peaks, cities, categories, delivery times? | Simulated |
| 7 | What-If Scenarios | What NOV and Adj EBITDA follow from a chosen order volume, net AOV and margin? | Parameters |
| (hidden) | Data Sources | Every dataset, its type and source. Opened from the small Sources button. | Register |

## Key insights (from the official data)

- **Scale:** Net order value (NOV) reached **INR 209.4 bn in Q2FY27**, up **79% YoY**, from INR 18.8 bn in Q1FY24.
- **Profitability:** Adjusted EBITDA went from **-INR 3.26 bn (Q1FY23)** to **+INR 1.84 bn (Q2FY27)**. Blinkit turned EBITDA-positive in **Q3FY26**.
- **Network:** Dark stores grew from **383 (Q1FY24) to 2,751 (Q2FY27)**, with 935 added in the last four quarters.
- **Customers:** Average monthly transacting customers rose from **3.9 mn to 37.0 mn** over the same period.
- **Store productivity held up:** NOV per store per day reached **INR 902k in Q2FY27** while the network more than doubled.
- **Competition:** In Q2FY27, Blinkit's NOV was about **3.2x Swiggy Instamart's** (a 76% share of the two), with **2.2x the dark stores**.
- **Revenue jump caveat:** Blinkit's reported revenue rises sharply from Q2FY26 because it moved to an **own-inventory model**, so revenue now includes the full value of goods sold. Use NOV for like-for-like growth.

## Screenshots

**Growth & Unit Economics**

![Growth & Unit Economics](screenshots/02_growth_unit_economics.jpg)

**Dark Stores & Customers**

![Dark Stores & Customers](screenshots/03_dark_stores_customers.jpg)

**Competition**

![Competition](screenshots/04_competition.jpg)

**Pricing & Catalog**

![Pricing & Catalog](screenshots/05_pricing_catalog.jpg)

**Orders & Delivery (Simulated)**

![Orders & Delivery (Simulated)](screenshots/06_orders_delivery_simulated.jpg)

**What-If Scenarios**

![What-If Scenarios](screenshots/07_what_if.jpg)

**Data Sources (hidden page)**

![Data Sources (hidden page)](screenshots/08_data_sources.jpg)

## Project structure

```
Blinkit Sales Analysis/
├── Blinkit_Quick-Commerce_Performance_Dashboard.pbix            <- open this in Power BI Desktop
├── Blinkit_Quick-Commerce_Performance_Dashboard.pbip            <- same report as a Power BI Project (Git-friendly)
├── Blinkit_Quick-Commerce_Performance_Dashboard.SemanticModel/  <- model in TMDL: tables, Power Query, DAX, relationships
├── Blinkit_Quick-Commerce_Performance_Dashboard.Report/         <- report pages and visuals (PBIR JSON)
├── Data/          <- 12 CSV files, incl. data_sources_register.csv (see docs/DATA_SOURCES.md)
├── screenshots/   <- one image per page
├── scripts/       <- Python used to build the CSVs and the simulated data
└── docs/
    ├── DATA_SOURCES.md   <- where every number comes from
    ├── DAX_MEASURES.md   <- all 136 measures
    └── BUILD_GUIDE.md    <- model design, Power Query steps, how to rebuild
```

## Data model

A star schema for the simulated operations data (`Orders` fact, `OrderItems` and `Deliveries` linked by `order_id`, `Products` and `Pricing` by `product_id`, plus a `Calendar` date table). The official KPI tables (`Quarterly`, `Annual`, `CustomerGrowth`, `DarkStores`, `Competitors`) are standalone tables. Quarter labels sort chronologically through a `quarter_index` sort-by column.

## How to open

1. Copy the whole folder anywhere.
2. Open `Blinkit_Quick-Commerce_Performance_Dashboard.pbix` in Power BI Desktop.
3. **Set the data path before refreshing.** The `DataFolder` parameter is set to a placeholder, `C:\BlinkitProject\Data\`. Either copy the `Data` folder there, or go to **Transform data > Edit parameters** and set `DataFolder` to the full path of this project's `Data\` folder (keep the trailing backslash). Then click **Refresh**. The report opens with data already loaded, so you only need this step to refresh.

## Tools and skills

Power BI Desktop · Power Query (M) · DAX (time-relative measures, CALCULATE / REMOVEFILTERS patterns, ratios) · data modelling · web data collection · Python (data preparation and simulation) · Power BI Project (PBIP / TMDL / PBIR) format.

## Honesty notes

- Official numbers are copied from company disclosures without changes. Derived columns (net additions, orders per customer, estimated orders per store per day) are labelled in the data and explained in `DATA_SOURCES.md`.
- Blank cells mean the company did not report that metric for that period. They are not zeros.
- Product prices are a snapshot from one storefront location on one day. Prices differ by city and change often.
- Orders and deliveries are **simulated**. They are useful for showing analysis techniques but are not real Blinkit transactions. Cities, payment mix and delivery-time behaviour are modelling assumptions.
- This is an independent portfolio project, not affiliated with Blinkit or Eternal Ltd.

## Update (02-Dec-2026): review changes

- New pages: **What-If Scenarios** (orders, net AOV and margin parameters) and a hidden **Data Sources** page (dataset register from `Data/data_sources_register.csv`), opened from the Sources button. The findings and recommendations are below instead of on a page.
- Navigation bar on every page plus a **Reset filters** button (Ctrl+click in Desktop, plain click in reading view).
- New measures: contribution and Adj EBITDA per order, QoQ and YoY indicators for orders, stores, customers and revenue, median and P90 delivery time, cancellation rate, peak order hour, price per kg / litre (parsed from pack size, food categories with 5+ items).
- Clearer labels: revenue not like-for-like from Q2FY26 (own-inventory model); share card renamed "Blinkit share of Blinkit + Instamart NOV"; pricing visuals marked FULL SCRAPE (5,704) or SAMPLE (493).
- Dynamic chart titles show the selected quarter range.
- Previous version kept in `_archive_v1/`.

## Findings (as of Q2FY27)

1. Growth is volume-led. NOV reached INR 209.4 bn in Q2FY27, up 79.3% YoY. Orders rose 79.1% to 398.9 mn while net AOV stayed between INR 518 and 547 for nine quarters.
2. Profitability has turned. Adj EBITDA has been positive for four straight quarters (Q3FY26 to Q2FY27), reaching INR 1.84 bn, or 0.88% of NOV. That is INR 4.6 per order, against minus INR 7.0 a year earlier.
3. Contribution per order improved from INR 24.3 (Q2FY26) to INR 28.0 (Q2FY27), and contribution margin rose from 4.6% to 5.3% of NOV.
4. Stores are getting busier. Dark stores grew 51.5% YoY (1,816 to 2,751) while orders grew 79.1%. NOV per store per day rose from INR 771k to INR 902k.
5. Blinkit's Q2FY27 NOV was 3.2x Swiggy Instamart's (INR 209.4 bn vs 65.9 bn) with 2.2x the stores. Blinkit's contribution is positive while Instamart's is still negative.
6. Discounting is broad: 80% of the 5,704 products scraped on 02-Dec-2026 were priced below MRP.

## Recommendations (analyst view)

1. **Lift basket size.** Net AOV has been flat for two years. At 400 mn orders a quarter, every INR 10 added to net AOV is about INR 4 bn of extra quarterly NOV. Bundles and higher-ticket categories (electronics, home, beauty) are the obvious levers.
2. **Tie store openings to throughput.** Store productivity is rising, so new stores are being absorbed. Use NOV per store per day as the gate for further expansion.
3. **Protect the margin trend.** Adj EBITDA per order is still small (INR 4.6). Watch discount depth and delivery cost per order as volumes grow.
4. **Plan delivery capacity for the evening peak and the slow tail.** In the simulated data the P90 delivery time is about 15.5 minutes against a 9.2-minute median (illustrative only).
5. **Watch Zepto.** It is unlisted, so only annual revenue and losses are available: FY26 revenue INR 226 bn with a net loss of INR 59 bn.
