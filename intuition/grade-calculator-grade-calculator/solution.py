def final_grade(scores, weights):
    # scores: one per piece of work, e.g. [80, 90, 70]
    # weights: how much each one counts, e.g. [20, 30, 50]
    # return one final grade
    if not scores or len(scores) != len(weights):
        raise ValueError("scores and weights must be non-empty and the same length")
    if any(w < 0 for w in weights):
        raise ValueError("weights must not be negative")
    total_weight = sum(weights)
    if total_weight == 0:
        raise ValueError("at least one weight must be positive")
    return sum(s * w for s, w in zip(scores, weights)) / total_weight
