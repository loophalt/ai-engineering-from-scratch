"""Vectors from scratch — the atom of machine learning.

A vector is an ordered list of numbers. Embeddings, weights, gradients:
all vectors. This module implements the core operations with plain
Python lists so you can see every multiplication happen.
"""
import math


def add(a, b):
    _check(a, b)
    return [x + y for x, y in zip(a, b)]


def subtract(a, b):
    _check(a, b)
    return [x - y for x, y in zip(a, b)]


def scale(a, k):
    return [x * k for x in a]


def dot(a, b):
    """Dot product: how much two vectors point the same way."""
    _check(a, b)
    return sum(x * y for x, y in zip(a, b))


def norm(a):
    """Length of a vector (Euclidean / L2 norm)."""
    return math.sqrt(dot(a, a))


def normalize(a):
    n = norm(a)
    if n == 0:
        raise ValueError("cannot normalize the zero vector")
    return scale(a, 1.0 / n)


def cosine_similarity(a, b):
    """1 = same direction, 0 = unrelated, -1 = opposite."""
    return dot(normalize(a), normalize(b))


def _check(a, b):
    if len(a) != len(b):
        raise ValueError(f"dimension mismatch: {len(a)} vs {len(b)}")


if __name__ == "__main__":
    cat = [0.9, 0.1, 0.2]
    dog = [0.8, 0.2, 0.1]
    car = [0.0, 0.1, 0.95]
    print("cos(cat, dog) =", round(cosine_similarity(cat, dog), 3))
    print("cos(cat, car) =", round(cosine_similarity(cat, car), 3))
