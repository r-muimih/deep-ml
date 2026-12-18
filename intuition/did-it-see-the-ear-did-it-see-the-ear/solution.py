import numpy as np

def shrink(window):
    # window: 2x2 ear scores (a numpy array), four neighbouring spots of the detector's map
    # window[0] is its top row, window[1][1] its bottom-right spot
    # return one score for the whole window, for the map a quarter the size
    window = np.asarray(window, dtype=float)
    if window.shape != (2, 2):
        raise ValueError("window must be 2x2")
    return float(window.max())
