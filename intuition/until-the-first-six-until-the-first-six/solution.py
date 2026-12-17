def chance_first_on(roll, p):
    # roll: which roll it is, 1 for the first roll, 2 for the second, ...
    # p: the chance that one roll succeeds, e.g. 1/6 for a six on a die
    # return the chance that the first success comes on exactly this roll
    if roll < 1 or roll != int(roll):
        raise ValueError("roll must be a whole number, at least 1")
    if not 0 <= p <= 1:
        raise ValueError("p must be between 0 and 1")
    return (1 - p) ** (int(roll) - 1) * p
