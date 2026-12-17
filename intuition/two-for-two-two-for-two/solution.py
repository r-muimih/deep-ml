def skill(made, shots, guess_weight):
    # made: free throws made
    # shots: free throws taken
    # guess_weight: how many shots your 50% guess is worth
    # return the chance they make the next one
    if shots < 0 or made < 0 or made > shots:
        raise ValueError("need 0 <= made <= shots")
    if guess_weight < 0:
        raise ValueError("guess_weight must not be negative")
    if shots + guess_weight == 0:
        raise ValueError("no shots and no guess weight: nothing to go on")
    return (made + 0.5 * guess_weight) / (shots + guess_weight)