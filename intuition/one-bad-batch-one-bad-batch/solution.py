import numpy as np

def step(grad, lr):
    # grad: this batch's gradient, [for w1, for w2] (a numpy array); it points uphill. Ordinary ones are 2.5 to 5 long
    # lr: the learning rate, 0.1
    # return the update to add to the weights, [change to w1, change to w2]
    grad = np.asarray(grad, dtype=float)
    max_norm = 5.0
    length = np.linalg.norm(grad)
    if length > max_norm:
        grad = grad * (max_norm / length)   # same direction, capped length
    return -lr * grad