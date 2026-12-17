import math

def wasted(true_chances, planned_chances):
    # true_chances: how often each outcome really happens
    # planned_chances: the chances you set your questions up for
    # return the extra yes/no questions per outcome, on average
    if not true_chances or len(true_chances) != len(planned_chances):
        raise ValueError("chances must be non-empty and the same length")
    if any(p < 0 for p in true_chances) or any(q < 0 for q in planned_chances):
        raise ValueError("chances must not be negative")
    total = 0.0
    for p, q in zip(true_chances, planned_chances):
        if p == 0:
            continue                 # never happens, costs nothing
        if q == 0:
            return float("inf")      # it happens but you planned no questions for it
        total += p * math.log2(p / q)
    return total
