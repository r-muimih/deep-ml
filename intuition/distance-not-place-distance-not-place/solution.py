import math

def tag(vector, position):
    # vector: a query or a key, [x, y]
    # position: where its word sits in the sentence, 0, 1, 2, ...
    # return the vector with the position worked in
    x, y = vector
    angle = position  # one radian per position (theta = 1)
    c, s = math.cos(angle), math.sin(angle)
    return [x * c - y * s, x * s + y * c]