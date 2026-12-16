import numpy as np

def main_direction(points):
    # points: [x, y] for each town
    # return the road's direction [dx, dy], length 1, that keeps
    # the towns most spread out once each moves onto the road
    # (either sign is fine)
    pts = np.asarray(points, dtype=float)
    if pts.ndim != 2 or pts.shape[1] != 2 or len(pts) == 0:
        raise ValueError("points must be a non-empty list of [x, y]")
    centred = pts - pts.mean(axis=0)           # where the road sits doesn't matter
    cov = centred.T @ centred / len(pts)       # 2x2: spreads on the diagonal, "together" off it
    values, vectors = np.linalg.eigh(cov)      # eigenvalues in ascending order
    if values[-1] <= 1e-15:
        return np.array([1.0, 0.0])            # all towns in one spot: any road is equally good
    direction = vectors[:, -1]                 # unit length, biggest eigenvalue
    if direction[0] < 0 or (direction[0] == 0 and direction[1] < 0):
        direction = -direction                 # fix the sign so the answer is repeatable
    return direction
