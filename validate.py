"""Check data/evaluations.csv for missing or invalid entries."""
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CSV_PATH = ROOT / "data" / "evaluations.csv"
MEASURES = ["accuracy", "relevance", "clarity", "completeness"]


def load():
    with open(CSV_PATH, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def check(row):
    errors = []
    for side in "ab":
        for m in MEASURES:
            if row[f"{side}_{m}"].strip() not in {"1", "2", "3", "4", "5"}:
                errors.append(f"{side}_{m} must be 1-5")
    if row["winner"].strip() not in {"A", "B", "Tie"}:
        errors.append("winner must be A, B or Tie")
    for field in ("explanation", "sources"):
        if not row[field].strip():
            errors.append(f"{field} is empty")
    low = any(row[f"{s}_accuracy"].strip() in {"1", "2", "3"} for s in "ab")
    if low and not row["corrected_answer"].strip():
        errors.append("corrected_answer is required")
    return errors


if __name__ == "__main__":
    rows = load()
    bad = 0
    for row in rows:
        errors = check(row)
        if errors:
            bad += 1
            print(f"Question {row['id']}: " + "; ".join(errors))
    print(f"{len(rows) - bad} of {len(rows)} evaluations complete")
    sys.exit(1 if bad else 0)
