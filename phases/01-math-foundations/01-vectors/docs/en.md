# 01 — Vectors: the atom of ML

## The problem

Models do not see cats, words or prices. They see **vectors** — ordered
lists of numbers. An embedding is a vector. A layer's weights are vectors.
A gradient is a vector. If vectors are fuzzy, everything after is fuzzy.

## Build It

A vector `[0.9, 0.1, 0.2]` is a point (or an arrow) in space. Four
operations do almost all the work:

```mermaid
flowchart LR
    A["➕ add / subtract<br/>move in space"] --> D["🎯 dot product<br/>alignment score"]
    B["✖️ scale<br/>stretch / shrink"] --> D
    D --> N["📏 norm<br/>length"]
    N --> C["🧭 cosine similarity<br/>direction only, -1..1"]
```

- **Add/subtract** — combine or compare positions, element by element.
- **Scale** — multiply every element by one number.
- **Dot product** — `a·b = Σ aᵢbᵢ`. Big when vectors point the same way,
  zero when perpendicular, negative when opposite. This single operation
  is the heartbeat of neural networks and search.
- **Norm** — length, `‖a‖ = √(a·a)`.
- **Cosine similarity** — dot product of normalized vectors: direction
  only, ignoring length. This is how embedding search ranks results.

```python
cat = [0.9, 0.1, 0.2]; dog = [0.8, 0.2, 0.1]; car = [0.0, 0.1, 0.95]
cosine_similarity(cat, dog)   # 0.987 — same neighbourhood
cosine_similarity(cat, car)   # 0.226 — far away
```

Run it: `python3 code/vectors.py`, tests: `python3 -m unittest discover -s code -v`

## Use It

In NumPy the same ideas are one-liners — `a @ b`, `np.linalg.norm(a)` —
and run in optimized C. You now know exactly what they compute, which is
the difference between using a library and being used by it.

## Failure modes

- **Dimension mismatch** — adding a 3-vector to a 4-vector is meaningless;
  our code raises instead of guessing.
- **Zero vector** — it has no direction, so cosine similarity is undefined.
  Real systems hit this with empty documents; guard for it.
- **Length dominating similarity** — raw dot product rewards long vectors.
  When only meaning matters, normalize first (cosine).

## Check yourself

Take `quiz.json`. You can now: compute dot products and norms by hand,
explain cosine similarity, and say why search engines normalize embeddings.
