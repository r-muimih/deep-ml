import numpy as np

def forgetting_cost(old_weights, new_weights, importance):
    # old_weights: where the old task left each weight
    # new_weights: where they are now
    # importance: how much the old task's loss rises if that weight moves by 1
    # return one number: the cost of the move
    old = np.asarray(old_weights, dtype=float)
    new = np.asarray(new_weights, dtype=float)
    imp = np.asarray(importance, dtype=float)
    if not (old.shape == new.shape == imp.shape):
        raise ValueError("old_weights, new_weights and importance must have the same shape")
    if np.any(imp < 0):
        raise ValueError("importance must not be negative")
    return float(np.sum(imp * (new - old) ** 2))
