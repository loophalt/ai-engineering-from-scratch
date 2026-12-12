# AGENTS.md — rules for AI agents working in this repo

- Every lesson follows the contract in LESSON_TEMPLATE.md. Do not add a
  lesson that is missing docs, code, tests, quiz or outputs.
- Run the lesson's tests before claiming a change works:
  `python3 -m unittest discover -s phases/<phase>/<lesson>/code`
- Write original explanations. Never copy text from other curricula or
  sources; teach the idea in your own words.
- Counts (lessons, phases) in README files are derived from the tree.
  If you add a lesson, tick its checkbox in the phase README in the same PR.
- Keep code dependency-light: standard library unless the lesson is about a
  specific framework.
- Do not edit SPONSORS.md, BACKERS.md or LICENSE in contributor PRs.
