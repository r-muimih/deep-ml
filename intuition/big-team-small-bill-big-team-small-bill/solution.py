import numpy as np

def estimate(match, quotes, k):
    # match: how well this house fits each appraiser's area (a numpy array, adding up to 1)
    # quotes: the price each appraiser would give, in $k (a numpy array)
    # k: how many appraisers the budget lets you call
    # return the firm's price for the house, in $k
    match = np.asarray(match, dtype=float)
    quotes = np.asarray(quotes, dtype=float)
    if match.ndim != 1 or match.shape != quotes.shape or match.size == 0:
        raise ValueError("match and quotes must be non-empty 1D arrays of the same length")
    if k < 1:
        raise ValueError("k must be at least 1")
    k = min(int(k), match.size)
    # the k best-fitting appraisers; ties go to the lower number
    order = np.lexsort((np.arange(match.size), -match))
    chosen = order[:k]
    weights = match[chosen]
    total = weights.sum()
    if total <= 0:
        return float(quotes[chosen].mean())   # none fits at all: plain average of those called
    return float(weights @ quotes[chosen] / total)
