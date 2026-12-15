def best_guess(readings, wobbles):
    # readings: what each thermometer says, in degrees
    # wobbles: how much each one typically misses by
    # return one best estimate of the temperature
    if not readings or len(readings) != len(wobbles):
        raise ValueError("readings and wobbles must be non-empty and the same length")
    if any(w < 0 for w in wobbles):
        raise ValueError("wobbles must not be negative")

    # A wobble of 0 means a perfect thermometer, which outweighs all the others.
    perfect = [r for r, w in zip(readings, wobbles) if w == 0]
    if perfect:
        return sum(perfect) / len(perfect)

    weights = [1 / w ** 2 for w in wobbles]
    return sum(r * wt for r, wt in zip(readings, weights)) / sum(weights)