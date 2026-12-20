def step_time(work, bytes_moved, compute_speed, memory_speed):
    # work: operations this step needs
    # bytes_moved: bytes it needs to move in and out of memory
    # compute_speed: operations the chip does per second
    # memory_speed: bytes the chip moves per second, at the same time as the math
    # return how many seconds the step takes
    if work < 0 or bytes_moved < 0:
        raise ValueError("work and bytes_moved must not be negative")
    if compute_speed <= 0 or memory_speed <= 0:
        raise ValueError("speeds must be positive")
    return max(work / compute_speed, bytes_moved / memory_speed)