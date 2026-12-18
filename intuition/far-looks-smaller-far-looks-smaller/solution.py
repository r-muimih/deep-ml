def project(side, ahead, f):
    # side: how far right of the camera's middle line the point is, in metres (left is negative)
    # ahead: how far in front of the camera the point is, in metres
    # f: how far the photo is from the pinhole (the focal length), in pixels
    # return where the point lands on the photo: pixels right of the photo's middle (left is negative)
    if ahead <= 0:
        raise ValueError("the point must be in front of the camera (ahead > 0)")
    return f * side / ahead
