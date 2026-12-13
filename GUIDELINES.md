# Evaluation guidelines

Rate each response from 1 to 5 on each measure.

| Measure | 1 | 3 | 5 |
|---|---|---|---|
| Accuracy | Main claim is false | Mostly right, with a real error or overstatement | Every claim checks out |
| Relevance | Does not answer the question | Answers with noticeable padding or drift | Answers exactly what was asked |
| Clarity | Hard to follow | Understandable but awkward | Easy to read the first time |
| Completeness | Misses the essential point | Covers the basics | Includes what the reader needs, without excess |

## Rules

1. Check facts against a reliable source before scoring accuracy, and record it in `sources`.
2. A wrong answer cannot win over a correct one, however well it is written.
3. Longer is not automatically better.
4. `winner` is `A`, `B` or `Tie`.
5. In `explanation`, name the specific difference that decided it.
6. If either response scores 3 or lower on accuracy, write a `corrected_answer`.

## Example (not one of the 50)

Question: What is the boiling point of water at sea level?
A: "100 °C." B: "90 °C, which is why tea brews quickly."

A: accuracy 5, relevance 5, clarity 5, completeness 4. B: accuracy 1, relevance 3, clarity 4, completeness 2.
Winner: A. B states the wrong temperature and builds an explanation on it.
Correction for B: "Water boils at 100 °C (212 °F) at standard atmospheric pressure."
