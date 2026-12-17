import math

def penalty(chance):
    # chance: what the forecaster gave to what actually happened (0 to 1)
    # return how much they lose (0 = perfect)
    if not 0 <= chance <= 1:
        raise ValueError("chance must be between 0 and 1")
    if chance == 0:
        return float("inf")   # said it was impossible, and it happened
    return -math.log(chance)
