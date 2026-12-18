import numpy as np

def fix(photo):
    # photo: the camera's photo, a numpy array of shape (13, 16, 3): each pixel's red, green and blue, from 0 to 255
    # photo[y, x] is one pixel, photo[:, :, 0] all the reds
    # return the photo with the light's colour taken out, as bright as it was, the same shape
    photo = np.asarray(photo, dtype=float)
    if photo.ndim != 3 or photo.shape[2] != 3:
        raise ValueError("photo must have shape (height, width, 3)")
    channel_mean = photo.reshape(-1, 3).mean(axis=0)   # the light's colour, estimated
    gray = channel_mean.mean()                         # overall brightness to keep
    if np.any(channel_mean == 0):
        return photo.copy()                            # a channel with no light at all: can't estimate it
    gain = gray / channel_mean                         # per-channel multiplier
    return np.clip(photo * gain, 0, 255)
