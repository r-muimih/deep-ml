import numpy as np

def long_run_shares(tomorrow):
    # tomorrow: tomorrow[i][j] is the chance tomorrow is weather j when today is weather i (a numpy array, each row adds up to 1)
    # return the long-run share of days in each weather, in the table's order, adding up to 1, e.g. [0.6, 0.4]
    P = np.asarray(tomorrow, dtype=float)
    if P.ndim != 2 or P.shape[0] != P.shape[1] or P.shape[0] == 0:
        raise ValueError("tomorrow must be a square table")
    if np.any(P < 0) or not np.allclose(P.sum(axis=1), 1.0):
        raise ValueError("rows must be chances that add up to 1")
    n = P.shape[0]
    # s @ P = s  and  sum(s) = 1, as one least-squares system
    A = np.vstack([P.T - np.eye(n), np.ones(n)])
    b = np.zeros(n + 1)
    b[-1] = 1.0
    s, *_ = np.linalg.lstsq(A, b, rcond=None)
    s = np.clip(s, 0.0, None)   # remove tiny negative rounding errors
    return s / s.sum()
