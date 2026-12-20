import numpy as np

def soft_targets(scores):
    # scores: the teacher's score for [cat, fox, dog, truck] (a numpy array); higher means more likely
    # return the shares the student learns from, one per class, adding up to 1
    scores = np.asarray(scores, dtype=float)
    if scores.size == 0:
        raise ValueError("scores must not be empty")
    temperature = 4.0                      # a choice: 1 = the teacher as it is, higher = softer
    scaled = scores / temperature
    shifted = scaled - scaled.max()        # keeps exp() from overflowing
    exps = np.exp(shifted)
    return exps / exps.sum()
