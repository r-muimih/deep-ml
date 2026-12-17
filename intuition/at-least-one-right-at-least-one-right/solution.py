import math

def pass_at_k(tries, correct, k):
    # tries: how many answers the model wrote
    # correct: how many of them are right
    # k: how many different answers you pick at random
    # return the chance at least one of your k is right
    if tries < 1 or not 0 <= correct <= tries or not 1 <= k <= tries:
        raise ValueError("need tries >= 1, 0 <= correct <= tries, 1 <= k <= tries")
    wrong = tries - correct
    if wrong < k:
        return 1.0  # fewer than k wrong answers: you must hit a right one
    return 1 - math.comb(wrong, k) / math.comb(tries, k)
