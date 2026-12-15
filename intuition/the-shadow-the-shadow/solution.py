import math

def shadow(arrow, direction):
    # arrow, direction: [across, up], e.g. [3, 4] and [1, 0]
    # return how far the arrow's shadow reaches along the direction
    # (negative if it falls backward)
    length = math.hypot(direction[0], direction[1])
    if length == 0:
        raise ValueError("direction must not be the zero arrow")
    return (arrow[0] * direction[0] + arrow[1] * direction[1]) / length