#!/usr/bin/env python3

import json
from app.config import LOG_PATH, OUTPUT_JSON
from app.analyzer import analyze_file
from app.lib.gemini_service import analyze_metrics

def main():
    metrics = analyze_file("./data/long_log_1500.txt")

    with open(OUTPUT_JSON, "w", encoding="utf-8") as out:
        json.dump(metrics, out, indent=2)

    print("--- Final Metrics ---")
    print(json.dumps(metrics, indent=2))

    ai_summary = analyze_metrics(metrics)

    print(ai_summary)

if __name__ == "__main__":
    main()