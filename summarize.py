"""Summarise completed evaluations into results/summary.md."""
from collections import Counter

from validate import MEASURES, ROOT, check, load


def main():
    rows = [r for r in load() if not check(r)]
    if not rows:
        raise SystemExit("No complete evaluations yet.")
    wins = Counter(r["winner"].strip() for r in rows)
    lines = [
        "# Summary",
        "",
        f"Completed evaluations: {len(rows)}",
        f"Wins: A {wins['A']}, B {wins['B']}, Tie {wins['Tie']}",
        "",
        "| Measure | Average A | Average B |",
        "|---|---|---|",
    ]
    for m in MEASURES:
        a, b = (sum(int(r[f"{s}_{m}"]) for r in rows) / len(rows) for s in "ab")
        lines.append(f"| {m.title()} | {a:.2f} | {b:.2f} |")
    out = ROOT / "results"
    out.mkdir(exist_ok=True)
    (out / "summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("Wrote results/summary.md")


if __name__ == "__main__":
    main()
