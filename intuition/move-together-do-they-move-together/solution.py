def together(xs, ys):
    # xs, ys: two lists of the same length, e.g. hours studied and test scores
    # return one number: how much they move together
    if len(xs) != len(ys) or not xs:
        raise ValueError("xs and ys must be non-empty and the same length")
    n = len(xs)
    mean_x = sum(xs) / n
    mean_y = sum(ys) / n
    dx = [x - mean_x for x in xs]
    dy = [y - mean_y for y in ys]
    spread_x = sum(d * d for d in dx) ** 0.5
    spread_y = sum(d * d for d in dy) ** 0.5
    if spread_x == 0 or spread_y == 0:
        return 0.0  # a list that never changes can't move with anything
    return sum(a * b for a, b in zip(dx, dy)) / (spread_x * spread_y)
