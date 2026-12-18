# Demo 1 — Messy CSV → Clean Excel Workbook + Charts

A small, dependency-light Python pipeline that takes a messy sales CSV and produces a
cleaned Excel workbook plus ready-to-share charts.

## What it does
- Normalises column names, drops exact duplicates
- Parses mixed date formats and currency strings (`$1,234.50`)
- Fills missing `units` with per-product median and missing prices with the overall median
- Computes `revenue = units × unit_price`, adds a `month` column
- Writes an Excel workbook (`cleaned_data`, `monthly`, `by_region`, `top_products`)
- Saves two PNG charts (monthly revenue, revenue by region)

## Run
```bash
python3 pipeline.py --input messy_sales.csv --outdir out
```

## Sample output
- 181 raw rows → 174 clean rows
- Total revenue: $151,516.56
- `out/cleaned_report.xlsx`
- `out/charts/monthly_revenue.png`, `out/charts/revenue_by_region.png`

## Stack
Python, pandas, matplotlib, openpyxl
