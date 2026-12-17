def combine(base_chance, clue_chances):
    # base_chance: chance it was the dog before any clue
    # clue_chances: chance it was the dog with each clue alone (same base)
    # return the chance it was the dog with all the clues
    if not 0 < base_chance < 1:
        raise ValueError("base_chance must be strictly between 0 and 1")
    if any(not 0 <= c <= 1 for c in clue_chances):
        raise ValueError("clue chances must be between 0 and 1")
    base_odds = base_chance / (1 - base_chance)
    odds = base_odds
    for c in clue_chances:
        if c == 1:
            return 1.0   # a clue that rules out the cat decides it
        if c == 0:
            return 0.0   # a clue that rules out the dog decides it
        odds *= (c / (1 - c)) / base_odds
    return odds / (1 + odds)