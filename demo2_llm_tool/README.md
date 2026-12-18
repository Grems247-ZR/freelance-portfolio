# Demo 2 — Batch LLM Enrichment Tool (CSV in → CSV out)

Classifies free-text customer messages into structured columns using any
OpenAI-compatible chat completions API. Ships with a deterministic `--mock` mode so
the pipeline can be tested without a key.

## What it does
- Reads a CSV of messages
- Calls the LLM with a JSON-only system prompt → `category`, `sentiment`, `summary`
- Writes an enriched CSV and prints category counts / negative share
- `--mock` runs a local keyword-based stub (no network, no API key)

## Run
```bash
# real mode
export OPENAI_API_KEY=sk-...
python3 llm_batch.py --input tickets.csv --out enriched.csv

# mock mode (demo / test)
python3 llm_batch.py --input tickets.csv --out enriched.csv --mock
```

## Sample output (mock mode)
```
Processed 12 rows -> enriched.csv
Category counts: {'billing': 3, 'bug': 3, 'feature_request': 3, 'other': 2, 'account': 1}
Negative share: 33%
```

## Stack
Python standard library only (`urllib.request`, `csv`, `json`, `re`); works with
OpenAI, Azure OpenAI-compatible endpoints, or local vLLM/Ollama gateways via
`OPENAI_BASE_URL` / `OPENAI_MODEL`.
