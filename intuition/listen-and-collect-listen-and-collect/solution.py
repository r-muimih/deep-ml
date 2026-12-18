import numpy as np

def attend(query, keys, values):
    # query: what "it" is looking for
    # keys: one row per word, what each word is
    # values: one row per word, what each word says
    # return one row: what "it" collects
    query = np.asarray(query, dtype=float)
    keys = np.asarray(keys, dtype=float)
    values = np.asarray(values, dtype=float)
    d = 1 if keys.ndim == 1 else keys.shape[-1]   # key width; one number per key means d = 1
    scores = keys @ query / np.sqrt(d)
    if scores.ndim != 1 or len(scores) != len(values):
        raise ValueError("need one key and one value per word")
    scores = scores - scores.max()                # keeps exp() from overflowing
    exps = np.exp(scores)
    shares = exps / exps.sum()
    return shares @ values