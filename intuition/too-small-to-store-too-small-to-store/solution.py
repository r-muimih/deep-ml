import math

def sentence_score(chances):
    # chances: the chance of each word in the sentence, in order
    # return one score: a likelier sentence scores higher
    if any(not 0 <= c <= 1 for c in chances):
        raise ValueError("each chance must be between 0 and 1")
    if any(c == 0 for c in chances):
        return float("-inf")   # a word that was "impossible" makes the sentence impossible
    return sum(math.log(c) for c in chances)