import math

def classify(point, known_points, labels):
    # point: a new fruit, [size, redness]
    # known_points: fruits you already know, one [size, redness] each
    # labels: their names, e.g. "apple"
    # return the label of the known fruit it's most like
    if not known_points or len(known_points) != len(labels):
        raise ValueError("known_points and labels must be non-empty and the same length")
    nearest = min(range(len(known_points)),
                  key=lambda i: math.dist(point, known_points[i]))
    return labels[nearest]