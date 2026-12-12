# Lesson Template

Every lesson in this curriculum has the same shape:

```
phases/<phase>/<NN-lesson-slug>/
  docs/en.md        # the explanation
  code/             # from-scratch implementation + tests
  quiz.json         # 6 questions
  outputs/          # one reusable artefact
```

## docs/en.md structure

1. **The problem** — what breaks without this idea (2-3 sentences, concrete).
2. **Build It** — the mechanism by hand, step by step, with the math you need.
3. **Use It** — the library/framework version, and what it does for you.
4. **Failure modes** — how this goes wrong in production, and how to notice.
5. **Check yourself** — point at quiz.json; list what the learner can now do.

## code/

- Plain Python, standard library first. Name files after the mechanism.
- Include `test_<name>.py` (unittest). Tests must pass before merge.
- A `__main__` demo that prints something a learner can sanity-check.

## quiz.json

```json
{
  "lesson": "01-vectors",
  "questions": [
    {"q": "...", "choices": ["...", "...", "...", "..."], "answer": 0,
     "why": "one sentence explaining the answer"}
  ]
}
```

Six questions. Test understanding and failure modes, not definitions.
Vary which position the correct answer sits in.

## outputs/

One artefact the learner keeps: a script, template, checklist or mini-tool,
with a short README saying what it is and when to reach for it.
