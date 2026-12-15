import numpy as np

def scores(movies, taste):
    # movies: the catalogue (a numpy array), one row per movie: how much of each genre it has
    # taste: how much you like each genre (a numpy array), the same genres in the same order
    # return how much you'll enjoy each movie: one score per movie
    movies = np.asarray(movies, dtype=float)
    taste = np.asarray(taste, dtype=float)
    if movies.ndim != 2 or taste.ndim != 1 or movies.shape[1] != taste.shape[0]:
        raise ValueError("movies must be (n_movies, n_genres) and taste must be (n_genres,)")
    return movies @ taste