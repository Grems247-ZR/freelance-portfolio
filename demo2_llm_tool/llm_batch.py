"""Demo 2: batch LLM enrichment tool (portfolio sample).

Reads a CSV of support messages, asks an OpenAI-compatible chat model to return
JSON {category, sentiment, summary} for each row, writes enriched CSV + stats.

- Real mode: set OPENAI_API_KEY (and optionally OPENAI_BASE_URL, OPENAI_MODEL).
- Mock mode: --mock (no network / no key; deterministic stub for demos & tests).

Usage:
    python llm_batch.py --input tickets.csv --out enriched.csv [--mock]
"""
import argparse
import csv
import json
import os
import re
import statistics
import urllib.request
from typing import Dict

SYSTEM = (
    "You classify customer support messages. Return ONLY JSON with keys "
    "category (one of: billing, bug, feature_request, account, other), "
    "sentiment (positive, neutral, negative), summary (<= 12 words)."
)


def call_llm(text: str) -> Dict:
    base = os.environ.get("OPENAI_BASE_URL", "https://api.openai.com/v1").rstrip("/")
    model = os.environ.get("OPENAI_MODEL", "gpt-4o-mini")
    body = json.dumps({
        "model": model,
        "temperature": 0,
        "messages": [
            {"role": "system", "content": SYSTEM},
            {"role": "user", "content": text},
        ],
    }).encode()
    req = urllib.request.Request(
        base + "/chat/completions",
        data=body,
        headers={
            "Content-Type": "application/json",
            "Authorization": "Bearer " + os.environ["OPENAI_API_KEY"],
        },
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        data = json.loads(resp.read())
    content = data["choices"][0]["message"]["content"]
    m = re.search(r"\{.*\}", content, re.S)
    return json.loads(m.group(0))


def mock_llm(text: str) -> Dict:
    t = text.lower()
    if any(w in t for w in ["refund", "charge", "invoice", "billing", "payment"]):
        cat = "billing"
    elif any(w in t for w in ["crash", "error", "bug", "broken", "fail"]):
        cat = "bug"
    elif any(w in t for w in ["add", "feature", "would be nice", "support for"]):
        cat = "feature_request"
    elif any(w in t for w in ["password", "login", "account", "sign in"]):
        cat = "account"
    else:
        cat = "other"
    neg = any(w in t for w in ["angry", "terrible", "worst", "unacceptable", "broken", "charged twice"])
    pos = any(w in t for w in ["thanks", "great", "love", "awesome"])
    sent = "negative" if neg else ("positive" if pos else "neutral")
    words = text.split()
    return {"category": cat, "sentiment": sent, "summary": " ".join(words[:10])}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--mock", action="store_true")
    args = ap.parse_args()

    with open(args.input, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    out_rows = []
    for r in rows:
        res = mock_llm(r["message"]) if args.mock else call_llm(r["message"])
        out_rows.append({**r, **res})

    with open(args.out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(out_rows[0].keys()))
        w.writeheader()
        w.writerows(out_rows)

    cats: Dict[str, int] = {}
    for r in out_rows:
        cats[r["category"]] = cats.get(r["category"], 0) + 1
    print(f"Processed {len(out_rows)} rows -> {args.out}")
    print("Category counts:", dict(sorted(cats.items(), key=lambda kv: -kv[1])))
    print(f"Negative share: {sum(r['sentiment'] == 'negative' for r in out_rows) / len(out_rows):.0%}")


if __name__ == "__main__":
    main()
