def accept(draft, big_choice):
    # draft: the next words the small model guessed, in order, e.g. ["fox", "jumped", "on"]
    # big_choice: what the big model would write at each spot, given the draft before it; one longer than draft
    # return the words to add to the text this round
    if len(big_choice) != len(draft) + 1:
        raise ValueError("big_choice must be one longer than draft")
    added = []
    for guess, correct in zip(draft, big_choice):
        added.append(correct)          # the big model's word is always right here
        if guess != correct:
            return added               # the draft went wrong: later spots are based on a wrong draft
    added.append(big_choice[-1])       # every guess matched: the spot after the draft is valid too
    return added
