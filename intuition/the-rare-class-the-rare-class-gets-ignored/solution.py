import numpy as np

def weights(labels):
    # labels: each payment's kind, 0 for honest and 1 for fraud (some shops have a kind 2 too) (a numpy array)
    # return one weight per payment: how much its mistake counts when the model trains
    labels = np.asarray(labels)
    if labels.size == 0:
        raise ValueError("labels must not be empty")
    kinds, counts = np.unique(labels, return_counts=True)
    # each kind gets total weight n / (number of kinds), split among its payments
    per_kind = labels.size / (len(kinds) * counts)
    lookup = dict(zip(kinds.tolist(), per_kind))
    return np.array([lookup[k] for k in labels.tolist()], dtype=float)
