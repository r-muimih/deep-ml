import math

def chance_of_heads(flips, heads, p):
    # flips: how many times the coin is flipped
    # heads: how many heads you want, exactly
    # p: the chance that one flip lands heads, e.g. 0.5 for a fair coin
    # return the chance of exactly that many heads
    if flips < 0:
        raise ValueError("flips must not be negative")
    if not 0 <= p <= 1:
        raise ValueError("p must be between 0 and 1")
    if heads < 0 or heads > flips:
        return 0.0  # impossible count
    return math.comb(flips, heads) * p ** heads * (1 - p) ** (flips - heads)
