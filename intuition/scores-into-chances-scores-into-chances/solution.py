import numpy as np

def chances(scores):
    # scores: one number per option, any size, can be negative
    # return one chance per option
    scores = np.asarray(scores, dtype=float)
    if scores.size == 0:
        raise ValueError("scores must not be empty")
    shifted = scores - scores.max()   # keeps exp() from overflowing
    exps = np.exp(shifted)
    return exps / exps.sum()
