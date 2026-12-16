import numpy as np

def move_shops(homes, shops):
    # homes: [x, y] for each home; each orders from its nearest shop
    # shops: [x, y] for each pizza shop
    # move every shop once so its customers' squared walks add up to the least
    # (a shop nobody orders from stays put); return the new [x, y] of each shop
    homes = np.asarray(homes, dtype=float)
    shops = np.asarray(shops, dtype=float)
    if shops.ndim != 2 or len(shops) == 0:
        raise ValueError("shops must be a non-empty list of [x, y]")
    new_shops = shops.copy()
    if len(homes) == 0:
        return new_shops
    # distance from every home to every shop: shape (n_homes, n_shops)
    gaps = np.linalg.norm(homes[:, None, :] - shops[None, :, :], axis=2)
    nearest = np.argmin(gaps, axis=1)      # ties go to the lower-numbered shop
    for i in range(len(shops)):
        customers = homes[nearest == i]
        if len(customers) > 0:
            new_shops[i] = customers.mean(axis=0)
    return new_shops