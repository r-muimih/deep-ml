def smooth(previous, reading, keep):
    # previous: the smoothed value so far
    # reading: the newest reading from the sensor
    # keep: 0 to 1, how much of previous to hold on to
    # return the new smoothed value
    if not 0 <= keep <= 1:
        raise ValueError("keep must be between 0 and 1")
    return keep * previous + (1 - keep) * reading
