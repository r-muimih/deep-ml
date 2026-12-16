import numpy as np

def complete(a, b, c, vectors):
    # "a is to b as c is to ?", e.g. complete("man", "king", "woman", vectors)
    # a, b, c: words: a is to b as c is to ?
    # vectors: {"man": [1.0, 1.0], "king": [4.0, 1.0], ...}
    # return a word: the closest word to c
    for w in (a, b, c):
        if w not in vectors:
            raise ValueError(f"unknown word: {w!r}")
    va, vb, vc = (np.asarray(vectors[w], dtype=float) for w in (a, b, c))
    target = vb - va + vc
    target_norm = np.linalg.norm(target)

    best_word, best_score = None, -np.inf
    for word, vec in vectors.items():
        if word in (a, b, c):
            continue
        vec = np.asarray(vec, dtype=float)
        norms = target_norm * np.linalg.norm(vec)
        score = float(target @ vec / norms) if norms > 0 else 0.0
        if score > best_score:
            best_word, best_score = word, score
    return best_word
