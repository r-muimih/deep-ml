import math

def split_score(left, right):
    # left, right: the labels ("toxic" or "safe") on each side
    # return how many yes/no questions the split saved, on average
    def entropy(labels):
        n = len(labels)
        if n == 0:
            return 0.0
        toxic = sum(1 for x in labels if x == "toxic")
        total = 0.0
        for count in (toxic, n - toxic):
            if count > 0:
                p = count / n
                total -= p * math.log2(p)
        return total

    n = len(left) + len(right)
    if n == 0:
        raise ValueError("the basket must not be empty")
    before = entropy(left + right)
    after = (len(left) / n) * entropy(left) + (len(right) / n) * entropy(right)
    return before - after
