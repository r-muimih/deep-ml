def worth(rewards, patience):
    # rewards: the reward at each coming step, starting with right now
    # patience: what a reward one step later is worth, as a share of the same reward now (0 to 1)
    # return what the whole list is worth right now
    if not 0 <= patience <= 1:
        raise ValueError("patience must be between 0 and 1")
    total = 0.0
    for r in reversed(rewards):
        total = r + patience * total   # worth now = reward now + patience * worth from the next step on
    return total
