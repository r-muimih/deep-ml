def chance_of_total(total, sides_a, sides_b):
    # total: the sum the two dice should add up to
    # sides_a, sides_b: how many faces each die has (6 for an ordinary die), numbered from 1
    # return the chance that one roll of the two dice adds up to total
    if sides_a < 1 or sides_b < 1:
        raise ValueError("each die needs at least one face")
    ways = sum(1 for a in range(1, sides_a + 1) if 1 <= total - a <= sides_b)
    return ways / (sides_a * sides_b)