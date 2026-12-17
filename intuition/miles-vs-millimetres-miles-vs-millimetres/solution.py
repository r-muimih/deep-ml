import numpy as np

def rescale(known, listings):
    # known: the houses on the books, one row each: [price, rooms, km to the station] (a numpy array)
    # listings: this week's new listings, the same three columns (a numpy array)
    # return known, listings: both tables, rescaled so every column counts fairly
    known = np.asarray(known, dtype=float)
    listings = np.asarray(listings, dtype=float)
    if known.ndim != 2 or listings.ndim != 2 or known.shape[1] != listings.shape[1]:
        raise ValueError("both tables must be 2D with the same columns")
    if len(known) == 0:
        raise ValueError("known must not be empty")
    mean = known.mean(axis=0)
    spread = known.std(axis=0)
    spread = np.where(spread == 0, 1.0, spread)   # a column that never varies carries no information
    return (known - mean) / spread, (listings - mean) / spread
