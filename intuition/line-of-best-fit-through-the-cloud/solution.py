def best_slope(xs, ys):
    # xs, ys: the points, point i is (xs[i], ys[i])
    # return the slope of the line y = slope * x that fits them best
    if len(xs) == 0 or len(xs) != len(ys):
        raise ValueError("xs and ys must be non-empty and the same length")
    xx = sum(x * x for x in xs)
    if xx == 0:
        raise ValueError("all x are 0, so the slope is undetermined")
    return sum(x * y for x, y in zip(xs, ys)) / xx
