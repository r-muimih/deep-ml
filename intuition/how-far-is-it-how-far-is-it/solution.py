def depth(x_left, x_right, f, baseline):
    # x_left: where the point lands on the left camera's photo, in pixels right of its middle
    # x_right: where it lands on the right camera's photo, in pixels right of its middle
    # f: both cameras' focal length (how far the photo is from the pinhole), in pixels
    # baseline: how far apart the two cameras are, in metres
    # return how many metres ahead of the cameras the point is
    disparity = x_left - x_right
    if disparity <= 0:
        raise ValueError("disparity must be positive: a point in front of the cameras shifts left between the photos")
    return f * baseline / disparity