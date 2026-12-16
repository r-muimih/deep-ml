import numpy as np

def chance_yes(score):
    # score: one number, positive leans yes, negative leans no
    # return the chance of yes
    score = float(score)
    if score >= 0:
        return float(1 / (1 + np.exp(-score)))
    e = np.exp(score)          # score is negative, so e is small and safe
    return float(e / (1 + e))
