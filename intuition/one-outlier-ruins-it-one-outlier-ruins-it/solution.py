import numpy as np

def quantize(weights, group_size):
    # weights: the numbers to store
    # group_size: how many neighbouring weights share one scale
    # a weight is stored as round(weight / scale), a whole number from -127 to 127
    # return the weights rebuilt from storage (stored number * scale)
    w = np.asarray(weights, dtype=float)
    if w.ndim != 1:
        raise ValueError("weights must be a 1D array")
    if group_size < 1 or int(group_size) != group_size:
        raise ValueError("group_size must be a whole number, at least 1")
    group_size = int(group_size)
    out = np.empty_like(w)
    for start in range(0, len(w), group_size):
        group = w[start:start + group_size]          # the last group may be shorter
        biggest = np.abs(group).max()
        if biggest == 0:
            out[start:start + group_size] = 0.0      # nothing to store, and no scale to divide by
            continue
        scale = biggest / 127
        stored = np.clip(np.round(group / scale), -127, 127)
        out[start:start + group_size] = stored * scale
    return out
