#!/usr/bin/env python3

import json
from app.config import LOG_PATH, OUTPUT_JSON
from app.analyzer import analyze_file

def main():
    metrics = analyze_file(LOG_PATH)

    with open(OUTPUT_JSON, "w", encoding="utf-8") as out:
        json.dump(metrics, out, indent=2)

    print("--- Final Metrics ---")
    print(json.dumps(metrics, indent=2))

if __name__ == "__main__":
    main()