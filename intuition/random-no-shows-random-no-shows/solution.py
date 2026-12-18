def drop(activations, kept, keep_chance):
    # activations: what each unit would pass on
    # kept: this time's coin flips, 1 = showed up, 0 = didn't
    # keep_chance: the chance each unit shows up
    # return what the layer passes on this time, one number per unit
    if len(activations) != len(kept):
        raise ValueError("activations and kept must be the same length")
    if not 0 < keep_chance <= 1:
        raise ValueError("keep_chance must be above 0 and at most 1")
    return [a * k / keep_chance for a, k in zip(activations, kept)]
