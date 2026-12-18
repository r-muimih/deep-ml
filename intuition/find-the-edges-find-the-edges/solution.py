import numpy as np

def edge(patch):
    # patch: 3x3 brightnesses (a numpy array), the pixel in the middle
    # patch[1][1] is the pixel, patch[0] the row above, patch[:, 0] the column to its left
    # return how strong the edge is at the pixel: how fast the brightness changes, per pixel
    patch = np.asarray(patch, dtype=float)
    if patch.shape != (3, 3):
        raise ValueError("patch must be 3x3")
    weights = np.array([1.0, 2.0, 1.0])
    # Sobel: smooth along one direction, difference along the other.
    # The weights add to 4 and the neighbours are 2 pixels apart, so divide by 8 for "per pixel".
    across = (patch[:, 2] - patch[:, 0]) @ weights / 8
    down = (patch[2, :] - patch[0, :]) @ weights / 8
    return float(np.hypot(across, down))
