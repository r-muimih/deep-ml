def roll(state, slope, step_size, keep):
    # state: [position, velocity], velocity = how far it moved last step
    # slope: how steeply the ground rises to the right here
    # step_size: how hard the slope pushes the ball each step
    # keep: 0 to 1, how much of its motion the ball keeps
    # return the new [position, velocity]
    if not 0 <= keep <= 1:
        raise ValueError("keep must be between 0 and 1")
    position, velocity = state
    velocity = keep * velocity - step_size * slope
    position = position + velocity
    return [position, velocity]