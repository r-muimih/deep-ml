import math

def steps(slopes_seen, step_size):
    # slopes_seen: one list per direction, every slope felt so far
    # step_size: the biggest step you'd ever take
    # return the step to take now in each direction
    result = []
    for history in slopes_seen:
        if not history:
            result.append(0.0)   # nothing felt yet: no reason to move
            continue
        mean_square = sum(g * g for g in history) / len(history)
        if mean_square == 0:
            result.append(0.0)   # flat so far: no reason to move
            continue
        mean_slope = sum(history) / len(history)   # the drift: where the slopes point on average
        result.append(-step_size * mean_slope / math.sqrt(mean_square))
    return result