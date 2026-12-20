def push(rewards):
    # rewards: the grader's reward for each of 8 answers to one question
    # return how hard to push each answer: + up, - down
    n = len(rewards)
    if n == 0:
        raise ValueError("rewards must not be empty")
    mean = sum(rewards) / n
    std = (sum((r - mean) ** 2 for r in rewards) / n) ** 0.5
    if std == 0:
        return [0.0] * n   # all answers equal: nothing to prefer
    return [(r - mean) / std for r in rewards]
