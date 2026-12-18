# Demo 3 — CSV Quick Insights (single-file web dashboard)

An offline, dependency-free HTML dashboard: drop a CSV file and get summary
statistics, a category bar chart, a histogram and a filterable table. All parsing
and charting happen locally in the browser — no server, no network calls.

## Features
- Drag-and-drop or file-picker CSV import (handles quoted fields)
- Auto-detects numeric vs. category columns; ID-like columns sorted last
- Dataset summary + numeric profile (count, mean, median, min, max, sum)
- Bar chart: sum / mean / count by category (canvas-drawn)
- Histogram: distribution of any numeric column
- Searchable preview table (first 300 matching rows)
- Responsive layout, no external libraries

## Run
```bash
open index.html          # macOS
# or double-click index.html in any browser
```

Try it with `../demo1_data_pipeline/messy_sales.csv`.

## Stack
HTML, CSS, vanilla JavaScript (Canvas 2D). Single file, ~20 KB.
