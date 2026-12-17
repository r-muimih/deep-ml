import numpy as np

def perplexity(chances):
    # chances: the chance the model gave each actual next word
    # return how confused it was, as "like choosing among k words"
    chances = np.asarray(chances, dtype=float)
    if chances.size == 0:
        raise ValueError("chances must not be empty")
    if np.any(chances < 0) or np.any(chances > 1):
        raise ValueError("each chance must be between 0 and 1")
    if np.any(chances == 0):
        return float("inf")   # an "impossible" word happened: infinitely confused
    return float(np.exp(-np.mean(np.log(chances))))
