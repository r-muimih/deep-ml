import numpy as np

def settle(rule, start):
    # rule: 2x2 (a numpy array); next year's pond is rule @ pond, a pond being [tadpoles, frogs]
    # start: this year's [tadpoles, frogs] (a numpy array)
    # return mix, growth: the [tadpole share, frog share] it settles on (adding to 1), and its growth per year
    rule = np.asarray(rule, dtype=float)
    pond = np.asarray(start, dtype=float)
    if rule.shape != (2, 2) or pond.shape != (2,):
        raise ValueError("rule must be 2x2 and start must have 2 numbers")
    if pond.sum() <= 0:
        raise ValueError("start must contain some animals")

    mix = pond / pond.sum()
    growth = 0.0
    for _ in range(100_000):
        nxt = rule @ mix
        growth = nxt.sum()          # mix adds to 1, so this is the size ratio
        if growth == 0:
            raise ValueError("the pond dies out")
        nxt = nxt / growth
        if np.allclose(nxt, mix, atol=1e-13, rtol=0):
            mix = nxt
            break
        mix = nxt
    return mix, float(growth)