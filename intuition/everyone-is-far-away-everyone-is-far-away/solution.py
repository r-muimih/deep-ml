import numpy as np
from statistics import NormalDist

def keep_dims(points, labels):
    # points: the known coins, one row each, 300 scanner readings across (a numpy array)
    # labels: each coin's kind, 1 for fake and 0 for real (a numpy array)
    # return the readings to keep: a list of column numbers, e.g. [3, 41, 97]
    points = np.asarray(points, dtype=float)
    labels = np.asarray(labels)
    if points.ndim != 2 or len(points) != len(labels):
        raise ValueError("points must be 2D with one label per row")
    fake = points[labels == 1]
    real = points[labels == 0]
    if len(fake) < 2 or len(real) < 2:
        raise ValueError("need at least two coins of each kind")

    # gap between the group averages, in units of how much that gap wobbles
    gap = fake.mean(axis=0) - real.mean(axis=0)
    wobble = np.sqrt(fake.var(axis=0, ddof=1) / len(fake)
                     + real.var(axis=0, ddof=1) / len(real))
    with np.errstate(divide="ignore", invalid="ignore"):
        t = np.abs(gap / wobble)
    t = np.nan_to_num(t, nan=0.0, posinf=np.inf)   # a column that never varies says nothing

    # per-column threshold so that ANY false alarm across all columns stays at 5%
    columns = points.shape[1]
    per_column = 1 - (1 - 0.05) ** (1 / columns)
    cutoff = NormalDist().inv_cdf(1 - per_column / 2)

    keep = np.flatnonzero(t > cutoff)
    if len(keep) == 0:
        keep = np.array([int(np.argmax(t))])        # always keep the single best column
    return [int(i) for i in keep]