import numpy as np

def listen(query, keys, position):
    # query: what the word at `position` is looking for
    # keys: one row per word of the sentence, what each word is
    # position: which word is reading (0 = the first word)
    # return one share per word, future words included
    query = np.asarray(query, dtype=float)
    keys = np.asarray(keys, dtype=float)
    if keys.ndim == 1:
        keys = keys[:, None]
        query = np.atleast_1d(query)
    if keys.ndim != 2 or query.ndim != 1 or keys.shape[1] != query.shape[0]:
        raise ValueError("keys must be (n_words, d) and query must be (d,)")
    n = len(keys)
    if not 0 <= position < n:
        raise ValueError("position must be a word of the sentence")
    scores = keys @ query
    scores[position + 1:] = -np.inf               # future words don't exist yet
    scores = scores - scores[: position + 1].max()
    exps = np.exp(scores)                         # exp(-inf) = 0
    return exps / exps.sum()