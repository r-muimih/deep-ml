def average_speed(speeds):
    # speeds: one per leg, in km/h; every leg is the same distance
    # return one speed for the whole trip
    if not speeds:
        raise ValueError("speeds must not be empty")
    if any(v <= 0 for v in speeds):
        raise ValueError("speeds must be positive")
    return len(speeds) / sum(1 / v for v in speeds)