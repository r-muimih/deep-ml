def pick(chances, roll):
    # chances: how often each outcome comes up, adding up to 1
    # roll: a fair random number, 0 <= roll < 1
    # return the outcome (an index) this roll gives
    if not chances:
        raise ValueError("chances must not be empty")
    if not 0 <= roll < 1:
        raise ValueError("roll must be at least 0 and below 1")
    running = 0.0
    for i, c in enumerate(chances):
        running += c
        if roll < running:
            return i
    return len(chances) - 1  # float rounding left a sliver at the end
