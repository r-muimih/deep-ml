import numpy as np

def twin_loss(similarities, twin, temperature):
    # similarities: how alike this crop is to each crop in the batch (-1 to 1)
    # twin: the index of the other crop of the same photo
    # temperature: how sharply to pick (small = sharp)
    # return one number: lower = it picks out its twin better
    s = np.asarray(similarities, dtype=float)
    if s.ndim != 1 or not 0 <= twin < len(s):
        raise ValueError("twin must be an index into similarities")
    if temperature <= 0:
        raise ValueError("temperature must be positive")
    scores = s / temperature
    shifted = scores - scores.max()                   # keeps exp() from overflowing
    log_total = np.log(np.exp(shifted).sum())
    return float(log_total - shifted[twin])           # -ln(softmax)[twin]
