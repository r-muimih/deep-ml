import numpy as np

def match(window, template):
    # window: a 3x3 patch of the photo (a numpy array), brightness 0 to 24
    # template: the 3x3 ball the robot looks for (a numpy array), the same size
    # return how well the window matches the template: the higher, the better
    w = np.asarray(window, dtype=float).ravel()
    t = np.asarray(template, dtype=float).ravel()
    if w.shape != t.shape:
        raise ValueError("window and template must be the same size")
    w = w - w.mean()
    t = t - t.mean()
    norms = np.linalg.norm(w) * np.linalg.norm(t)
    if norms == 0:
        return 0.0   # a flat patch has no shape to match
    return float(w @ t / norms)