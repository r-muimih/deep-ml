import math

def safety(points, labels, line):
    # points: [x, y] for each animal
    # labels: +1 for a sheep, -1 for a goat
    # line: [w1, w2, b], the fence w1*x + w2*y + b = 0 (positive side = sheep)
    # return how safely the fence separates them, negative if any are on the wrong side
    if not points or len(points) != len(labels):
        raise ValueError("points and labels must be non-empty and the same length")
    w1, w2, b = line
    length = math.hypot(w1, w2)
    if length == 0:
        raise ValueError("w1 and w2 must not both be zero")
    return min(label * (w1 * x + w2 * y + b) / length
               for (x, y), label in zip(points, labels))
