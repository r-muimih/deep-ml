import numpy as np

def chances(scores, temperature):
    # scores: one number per word, higher = more likely
    # temperature: how bold to be (1 = the model as it is)
    # return one chance per word
    scores = np.asarray(scores, dtype=float)
    if scores.size == 0:
        raise ValueError("scores must not be empty")
    if temperature < 0:
        raise ValueError("temperature must not be negative")
    if temperature == 0:
        # the coldest limit: all the chance goes to the top word (shared if tied)
        top = scores == scores.max()
        return top / top.sum()
    scaled = scores / temperature
    shifted = scaled - scaled.max()   # keeps exp() from overflowing
    exps = np.exp(shifted)
    return exps / exps.sum()
