# Contributing

Thanks for helping build this curriculum. The bar is simple: **a learner who
finishes your lesson can rebuild the mechanism without looking.**

## Adding a lesson

1. Pick a planned lesson from a phase README (or open an issue proposing one).
2. Copy the shape in [LESSON_TEMPLATE.md](LESSON_TEMPLATE.md):
   `docs/en.md`, `code/` with tests, `quiz.json` (6 questions), `outputs/`
   with one reusable artefact.
3. Code must run with the standard library unless the lesson is explicitly
   about a framework. Tests must pass: `python3 -m unittest discover`.
4. Write in your own words. No copied text from other curricula, books or
   blog posts — learn the idea, then teach it your way.
5. Tick the lesson's checkbox in the phase README in the same PR.

## Fixing things

Typos, broken code, unclear explanations, missing tests: open a PR directly.
For bigger restructures, open an issue first so we can agree on the shape.

## Review

Maintainers check: correctness, the lesson contract, original wording, and
whether the quiz tests understanding rather than recall.
