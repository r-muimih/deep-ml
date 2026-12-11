import math

def average_growth(factors):
    # factors: one per year, e.g. [1.5, 0.5] is +50% then -50%
    # return one yearly factor that stands for all the years
    if not factors:
        raise ValueError("factors must not be empty")
    if any(f < 0 for f in factors):
        raise ValueError("factors must not be negative")
    return math.prod(factors) ** (1 / len(factors))