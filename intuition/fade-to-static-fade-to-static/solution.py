import numpy as np

def blend(picture, noise, noise_weight):
    # picture, noise: 16 pixels each, both spread 1, unrelated
    # noise_weight: 0 = all picture, 1 = all noise; the noise goes in times this
    # return the 16 blended pixels, still spread 1
    picture = np.asarray(picture, dtype=float)
    noise = np.asarray(noise, dtype=float)
    if picture.shape != noise.shape:
        raise ValueError("picture and noise must have the same shape")
    if not 0 <= noise_weight <= 1:
        raise ValueError("noise_weight must be between 0 and 1")
    keep = np.sqrt(1 - noise_weight ** 2)
    return keep * picture + noise_weight * noise
