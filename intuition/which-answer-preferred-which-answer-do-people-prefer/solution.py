import math

def chance_first_wins(score_first, score_second):
    # score_first, score_second: the reward model's scores for two answers
    # return the chance a person picks the first answer
    gap = score_first - score_second
    if gap >= 0:
        return 1 / (1 + math.exp(-gap))
    e = math.exp(gap)   # gap is negative, so e is small and safe
    return e / (1 + e)
