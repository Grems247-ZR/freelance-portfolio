# Freelance Portfolio — Small Automation & Data Samples

Three small, runnable samples showing the kind of work I do on Upwork:

| # | Sample | What it shows | Stack |
|---|--------|---------------|-------|
| 1 | [Messy CSV → Clean Excel + Charts](demo1_data_pipeline/) | Data cleaning pipeline: dedupe, date/currency parsing, median imputation, Excel workbook, PNG charts | Python, pandas, matplotlib, openpyxl |
| 2 | [Batch LLM Enrichment Tool](demo2_llm_tool/) | Classify/summarise free-text CSV rows via any OpenAI-compatible API; deterministic `--mock` mode for testing | Python (stdlib only) |
| 3 | [CSV Quick Insights Dashboard](demo3_web_dashboard/) | Single-file offline web app: drop a CSV, get stats, charts and a filterable table | HTML/CSS/vanilla JS, Canvas |

![CSV Quick Insights dashboard](demo3_screenshot.png)

## Quick start

```bash
# Demo 1
pip install pandas matplotlib openpyxl
cd demo1_data_pipeline
python pipeline.py --input messy_sales.csv --outdir out

# Demo 2 (mock mode — no API key needed)
cd demo2_llm_tool
python llm_batch.py --input tickets.csv --out enriched.csv --mock

# Demo 3
open demo3_web_dashboard/index.html
```

## Notes
- Each demo is self-contained and has its own README.
- Demo 1 sample data: 181 raw rows → 174 clean rows, $151,516.56 total revenue.
- Demo 2 sends one request per row and expects a JSON object back; keys are normalised with a regex fallback.
- Demo 3 has no dependencies at all; try it with `demo1_data_pipeline/messy_sales.csv`.
