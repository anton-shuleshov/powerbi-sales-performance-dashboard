# Sales Performance Dashboard | Business Intelligence & Data Analytics

### Power BI · Power Query · DAX · Data Modeling · Commercial Performance

An end-to-end business intelligence project transforming sales transactions and related customer reference tables into an interactive management dashboard. The report combines **data preparation, relationship modeling, KPI validation, and business-oriented visual analysis**—not just chart creation.

[**Download Power BI report (.pbix)**](Sales_Perfomance_Portfolio.pbix) · [**View PDF report**](Sales_Perfomance_Portfolio.pdf) · [**Source spreadsheets**](Data/)

[![Sales Performance Dashboard](dashbord.png)](dashbord.png)

> **Project type:** Educational data analytics portfolio project  
> **Author:** Anton Shuleshov  
> **Primary tools:** Microsoft Power BI Desktop, Power Query (M), DAX, Microsoft Excel

## Business problem

How can sales managers monitor revenue and profitability, evaluate discounting, identify important customers, and compare performance across time, regions and business divisions?

## Analytical workflow

| Stage | Implementation | Demonstrated skill |
| --- | --- | --- |
| Data acquisition | Import five related Excel datasets | Multi-source data integration |
| Data profiling | Inspect types, missing values and inconsistent dates | Data-quality assessment |
| Data preparation | Transform sales and lookup tables using Power Query | ETL / data cleaning |
| Data validation | Correct a margin field incorrectly typed as a date; handle Excel date representations and missing delivery dates | Troubleshooting and quality controls |
| Data modeling | Relate transactions, customers, addresses, regions and divisions using business keys | Relational modeling, filter context |
| KPI calculations | Calculate and aggregate sales, gross profit, margins, discounts and customer metrics | DAX, business metric definitions |
| Analysis | Compare monthly trends, regions, divisions and major customers | Exploratory and commercial analytics |
| Delivery | Build interactive visuals and slicers; export PBIX and PDF | BI reporting and data storytelling |

## Data sources and relationships

| Table | Purpose |
| --- | --- |
| `SALESDATA` (sales fact table / `Sheet1` in the model) | Sales transactions, quantities, values and dates |
| `CUSTOMERS` | Customer-level attributes and business keys |
| `CUSTOMERADDRESS` | Geographic customer information |
| `REGION` | Region lookup |
| `DIVISION` | Division lookup |

The model uses customer and lookup identifiers to connect transactional and descriptive data. Relationships and aggregation behavior should be reviewed when adapting the model to new data.

## Dashboard KPIs

- Total Sales
- Gross Profit
- Gross Profit Margin
- Customers
- Quantity Sold
- Total Discount
- Discount Rate
- Sales per Item
- Average Sale per Customer
- Average Discount

## Dashboard analysis

- **Monthly Sales Trend:** sales performance over time.
- **Sales by Region:** geographic business comparisons.
- **Sales by Division:** performance across organizational units.
- **Top 10 Customers:** customer contribution and concentration.
- **Sales by Country:** geographic context; map-service rendering may vary by client and locale.
- **Interactive filters:** region, division and year.

## Technical competencies

**Power Query / ETL:** import, type conversion, date handling, data cleanup and troubleshooting.  
**Data modeling:** multi-table relationships, fact and lookup tables, aggregation logic.  
**DAX:** measures for financial, sales and customer performance indicators.  
**Business intelligence:** KPI selection, performance comparison, interactive reporting and presentation.

The report was implemented in Power BI with Power Query and DAX.

## Repository files

- `Sales_Perfomance_Portfolio.pbix` — interactive Power BI report.
- `Sales_Perfomance_Portfolio.pdf` — static report.
- `dashbord.png` — dashboard screenshot (original filename retained for compatibility).
- `Data/` — educational source spreadsheets.
- `Sales_Perfomance_Portfolio.pbip` — retained project entry point only; its referenced `.Report` folder and semantic model are absent. Use the complete PBIX file instead.

## Reproduce or adapt

1. Download the [PBIX report](Sales_Perfomance_Portfolio.pbix). The PBIP entry point cannot open on its own.
2. Open in a recent version of Power BI Desktop.
3. If refreshing, update Excel source paths in **Transform data → Data source settings** to the location of the files in `Data/`.
4. Refresh, review model relationships and validate KPIs against the source data.
5. Use slicers to explore results by business unit, geography and year.

## Recreate an editable PBIP source project

The historical PBIP entry file is incomplete; the missing report/model folders cannot be recovered from that entry file alone. Use the existing PBIX as the source of truth. Open it in Power BI Desktop on Windows, update the five Excel source locations as needed, refresh and check the KPI totals. Use File → Save as and select Power BI Project (.pbip) where supported. Save the project in a new local directory and retain both generated report and semantic model folders. Do not overwrite the historical PBIX. The generated project should be checked in Desktop before replacing the incomplete entry file.

## Scope and interpretation

This is an educational portfolio dataset, not a live operational reporting system. The author confirms permission to publish the supplied portfolio data; any real personal identifiers in customer/address fields require separate privacy review. Values depend on source data and filter context. Business conclusions should be interpreted within those constraints.

---

**Anton Shuleshov** · Business & Data Analytics · Power BI / Data Modeling / ETL

## Source languages

This historical dashboard is distributed as a binary PBIX. Its DAX and Power Query definitions are embedded in that file, so GitHub may show no language breakdown. The incomplete PBIP entry file is not a substitute for the full model.

## Maintenance and verification

[![Portfolio file integrity](https://github.com/anton-shuleshov/powerbi-sales-performance-dashboard/actions/workflows/portfolio-integrity.yml/badge.svg)](https://github.com/anton-shuleshov/powerbi-sales-performance-dashboard/actions/workflows/portfolio-integrity.yml)

The complete PBIX is the recommended deliverable. The retained PBIP entry point is intentionally incomplete; the current review did not independently verify Desktop rendering or source refresh. Run `python scripts/validate_portfolio.py` for read-only file and source checks. The workflow does not execute the Power BI engine, and its status is not a guarantee of KPI correctness. Historical source files and reports have not been altered in this audit.
