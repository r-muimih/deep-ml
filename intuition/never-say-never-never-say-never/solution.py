def next_chances(counts):
    # counts[i]: how often letter i came after a "t" in training
    # letters, in order: a, e, h, i, o, u
    # return one chance per letter
    if len(counts) == 0 or any(c < 0 for c in counts):
        raise ValueError("counts must be non-empty and not negative")
    total = sum(counts) + len(counts)
    return [(c + 1) / total for c in counts]
