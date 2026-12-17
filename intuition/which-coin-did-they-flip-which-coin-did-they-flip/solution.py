import math

def most_likely_coin(flips, coins):
    # flips: what the magician threw, in order: 1 = heads, 0 = tails (a list)
    # coins: each coin's chance of landing heads, e.g. [0.3, 0.9] (a list)
    # return the position in coins of the coin most likely to have thrown these flips, e.g. 0
    if not coins:
        raise ValueError("coins must not be empty")
    if any(not 0 <= p <= 1 for p in coins):
        raise ValueError("each coin's chance must be between 0 and 1")
    heads = sum(1 for f in flips if f == 1)
    tails = len(flips) - heads

    def log_likelihood(p):
        total = 0.0
        if heads:
            total += heads * math.log(p) if p > 0 else float("-inf")
        if tails:
            total += tails * math.log(1 - p) if p < 1 else float("-inf")
        return total

    scores = [log_likelihood(p) for p in coins]
    return scores.index(max(scores))   # ties go to the first coin
