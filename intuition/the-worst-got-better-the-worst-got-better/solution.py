def expected_retest(first, second, score):
    # first: each student's score on test 1 (a list)
    # second: the same students' scores on test 2, in the same order (a list)
    # score: a test-1 score, e.g. 55
    # return the expected test-2 score of a student who scored that on test 1, e.g. 61.0
    n = len(first)
    if n == 0 or n != len(second):
        raise ValueError("first and second must be non-empty and the same length")
    mean_x = sum(first) / n
    mean_y = sum(second) / n
    var_x = sum((x - mean_x) ** 2 for x in first)
    if var_x == 0:
        return mean_y   # everyone scored the same on test 1: nothing to learn from it
    cov = sum((x - mean_x) * (y - mean_y) for x, y in zip(first, second))
    slope = cov / var_x
    return mean_y + slope * (score - mean_x)
