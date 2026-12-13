"""Rate unfinished questions one at a time. Progress is saved after each."""
import csv
import json

from validate import CSV_PATH, MEASURES, ROOT, check, load


def ask(prompt, allowed=None):
    while True:
        value = input(prompt).strip()
        if value and (allowed is None or value in allowed):
            return value
        print("  Please enter " + (", ".join(sorted(allowed)) if allowed else "some text"))


def save(rows):
    with open(CSV_PATH, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)


def main():
    path = ROOT / "data" / "questions.json"
    questions = {str(q["id"]): q for q in json.loads(path.read_text(encoding="utf-8"))}
    rows = load()
    for row in rows:
        if not check(row):
            continue
        q = questions[row["id"]]
        print(f"\n[{row['id']}/{len(rows)}] {q['category']}: {q['question']}")
        print(f"\nA: {q['response_a']}\nB: {q['response_b']}\n")
        for side in "ab":
            for m in MEASURES:
                row[f"{side}_{m}"] = ask(f"{side.upper()} {m} (1-5): ", set("12345"))
        row["winner"] = ask("Winner (A, B, Tie): ", {"A", "B", "Tie"})
        row["explanation"] = ask("Why: ")
        if any(int(row[f"{s}_accuracy"]) <= 3 for s in "ab"):
            row["corrected_answer"] = ask("Corrected answer: ")
        row["sources"] = ask("Source you checked: ")
        save(rows)
    print("\nAll questions are rated.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nStopped. Finished questions are saved.")
