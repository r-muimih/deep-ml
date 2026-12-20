def estimate(ratings, asked_chances, wanted_chances):
    # ratings[i]: what the i-th person you asked said (1 to 10)
    # asked_chances[i]: how common their kind is in the crowd you asked
    # wanted_chances[i]: how common their kind is in the crowd you want
    # return the average rating you'd expect in the crowd you want
    n = len(ratings)
    if n == 0 or len(asked_chances) != n or len(wanted_chances) != n:
        raise ValueError("ratings, asked_chances and wanted_chances must be non-empty and the same length")
    if any(a <= 0 for a in asked_chances):
        raise ValueError("asked_chances must be positive")
    return sum(r * w / a for r, a, w in zip(ratings, asked_chances, wanted_chances)) / n
