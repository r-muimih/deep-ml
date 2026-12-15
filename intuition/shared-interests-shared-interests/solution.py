def overlap(likes_a, likes_b):
    # likes_a, likes_b: what each person is into, e.g. ["chess", "jazz"]
    # return how much their interests overlap: 0 = nothing, 1 = identical
    a = set(likes_a)
    b = set(likes_b)
    if not a and not b:
        return 1.0  # two empty lists are identical
    return len(a & b) / len(a | b)
