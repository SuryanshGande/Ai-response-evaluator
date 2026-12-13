# AI Response Evaluation and Benchmarking

50 questions across 10 subjects, each with two AI-generated responses, compared using a four-part rubric: accuracy, relevance, clarity and completeness.

## Contents

| Path | Purpose |
|---|---|
| `data/questions.md` | Readable list of questions and responses |
| `data/questions.json` | The same data for scripts |
| `data/evaluations.csv` | Ratings, winner, explanation, corrections, sources |
| `GUIDELINES.md` | Rubric and judging rules |
| `scripts/rate.py` | Command-line rating tool |
| `scripts/validate.py` | Checks that evaluations are complete |
| `scripts/summarize.py` | Writes `results/summary.md` |

## Usage

Requires Python 3.8 or later, with no extra packages.

    python scripts/rate.py
    python scripts/validate.py
    python scripts/summarize.py

