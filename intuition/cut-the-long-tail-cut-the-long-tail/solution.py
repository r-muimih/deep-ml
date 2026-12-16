def keep(chances, share):
    # chances: one per word, adding up to 1
    # share: how much of the chance the kept words should cover
    # return the indexes of the words to keep
    if not chances:
        raise ValueError("chances must not be empty")
    if not 0 < share <= 1:
        raise ValueError("share must be above 0 and at most 1")
    # most likely first; ties keep their original order
    order = sorted(range(len(chances)), key=lambda i: (-chances[i], i))
    kept = []
    covered = 0.0
    for i in order:
        kept.append(i)
        covered += chances[i]
        if covered >= share - 1e-12:   # small slack for float rounding
            break
    return kept
