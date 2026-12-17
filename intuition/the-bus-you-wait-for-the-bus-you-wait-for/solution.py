import numpy as np

def average_wait(gaps):
    # gaps: the minutes between one bus and the next, through the day, e.g. [5, 15] (a numpy array)
    # return how long a passenger who turns up at a random moment waits for the next bus, on average, in minutes
    gaps = np.asarray(gaps, dtype=float)
    if gaps.size == 0 or np.any(gaps < 0) or gaps.sum() == 0:
        raise ValueError("gaps must be non-empty, not negative, and not all zero")
    return float((gaps ** 2).sum() / (2 * gaps.sum()))
