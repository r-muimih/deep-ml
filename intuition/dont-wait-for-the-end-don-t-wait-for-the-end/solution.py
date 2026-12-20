def update(guess_here, reward, guess_next, patience, rate):
    # guess_here: your guess of what the square you just left is worth
    # reward: what you got for this step
    # guess_next: your guess of what the square you landed on is worth (0 if the game ended)
    # patience: what a reward one step later is worth, as a share of one now
    # rate: how far one step may move a guess (0 to 1)
    # return your new guess for the square you just left
    if not 0 <= patience <= 1 or not 0 <= rate <= 1:
        raise ValueError("patience and rate must be between 0 and 1")
    target = reward + patience * guess_next
    return guess_here + rate * (target - guess_here)
