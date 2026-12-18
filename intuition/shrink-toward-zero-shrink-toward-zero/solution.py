def careful_slope(xs, ys, caution):
    # xs, ys: the points, point i is (xs[i], ys[i])
    # caution >= 0: how much to distrust a slope built on little evidence
    # return the slope of the line y = slope * x
    if len(xs) != len(ys):
        raise ValueError("xs and ys must be the same length")
    if caution < 0:
        raise ValueError("caution must not be negative")
    xx = sum(x * x for x in xs)
    if xx + caution == 0:
        return 0.0  # no evidence and no caution: any slope fits equally, so stay flat
    return sum(x * y for x, y in zip(xs, ys)) / (xx + caution)