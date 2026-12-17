import math

def uncertainty(chances):
    # chances: one chance per outcome, adding up to 1
    # return how uncertain the outcome is (0 = you already know)
    if not chances or any(c < 0 for c in chances):
        raise ValueError("chances must be non-empty and not negative")
    # outcomes with chance 0 never happen and add nothing
    return sum(-c * math.log2(c) for c in chances if c > 0)