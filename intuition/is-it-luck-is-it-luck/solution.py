import math

def surprise(heads, flips):
    # heads: how many of the flips came up heads
    # flips: how many times the coin was flipped
    # return 1 if a fair coin would do this easily, near 0 if it's very surprising
    if flips < 0 or heads < 0 or heads > flips:
        raise ValueError("need 0 <= heads <= flips")
    gap = abs(2 * heads - flips)   # distance from the middle, doubled to stay in whole numbers
    ways = sum(math.comb(flips, k) for k in range(flips + 1)
               if abs(2 * k - flips) >= gap)
    return ways / 2 ** flips
