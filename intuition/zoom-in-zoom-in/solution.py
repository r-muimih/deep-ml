import numpy as np

def between(square, fx, fy):
    # square: the 4 old pixels around the new one (a 2x2 numpy array): square[0] the top two, square[1] the bottom two
    # fx: how far across the new pixel sits, 0 at the left pixels to 1 at the right ones
    # fy: how far down it sits, 0 at the top pixels to 1 at the bottom ones
    # return the new pixel's brightness
    square = np.asarray(square, dtype=float)
    if square.shape != (2, 2):
        raise ValueError("square must be 2x2")
    if not (0 <= fx <= 1 and 0 <= fy <= 1):
        raise ValueError("fx and fy must be between 0 and 1")
    top = square[0, 0] * (1 - fx) + square[0, 1] * fx
    bottom = square[1, 0] * (1 - fx) + square[1, 1] * fx
    return float(top * (1 - fy) + bottom * fy)
