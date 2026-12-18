import numpy as np

def listen(query, keys):
    # query: what "it" is looking for, [animal, place]
    # keys: one row per word, what each word is, [animal, place]
    # return one share per word: how much "it" listens to it
    query = np.asarray(query, dtype=float)
    keys = np.asarray(keys, dtype=float)
    if keys.ndim != 2 or query.ndim != 1 or keys.shape[1] != query.shape[0]:
        raise ValueError("keys must be (n_words, d) and query must be (d,)")
    if len(keys) == 0:
        raise ValueError("keys must not be empty")
    scores = keys @ query
    scores = scores - scores.max()          # keeps exp() from overflowing
    exps = np.exp(scores)
    return exps / exps.sum()