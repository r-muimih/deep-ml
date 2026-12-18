def out_size(n, window, pad, step):
    # n: how many pixels long one side of the picture is (13 across, 10 down)
    # window: how many pixels wide the square window is
    # pad: how many blank pixels are added at each end before it slides
    # step: how many pixels the window moves each time
    # return how many places along this side the window stops
    if window < 1 or step < 1 or pad < 0 or n < 0:
        raise ValueError("need window >= 1, step >= 1, pad >= 0, n >= 0")
    room = n + 2 * pad - window
    if room < 0:
        return 0   # the window doesn't fit even once
    return room // step + 1
