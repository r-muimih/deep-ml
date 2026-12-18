def sees(widths, steps):
    # widths: how wide each layer's window is, first layer first
    # steps: how far each layer's window moves each time
    # return how many input pixels one output of the last layer sees
    if len(widths) != len(steps):
        raise ValueError("widths and steps must be the same length")
    if any(w < 1 for w in widths) or any(s < 1 for s in steps):
        raise ValueError("widths and steps must be at least 1")
    seen = 1   # an input pixel sees only itself
    jump = 1   # distance in input pixels between neighbouring outputs
    for w, s in zip(widths, steps):
        seen += (w - 1) * jump
        jump *= s
    return seen