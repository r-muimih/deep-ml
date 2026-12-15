import numpy as np

def all_scores(movies, tastes):
    # movies: the catalogue (a numpy array), one row per movie: how much of each genre it has
    # tastes: everyone's tastes (a numpy array), one column per person: tastes[:, j] is how much person j likes each genre
    # return a table: one row per movie, one column per person, each cell how much that person will enjoy that movie
    movies = np.asarray(movies, dtype=float)
    tastes = np.asarray(tastes, dtype=float)
    if movies.ndim != 2 or tastes.ndim != 2 or movies.shape[1] != tastes.shape[0]:
        raise ValueError("movies must be (n_movies, n_genres) and tastes must be (n_genres, n_people)")
    return movies @ tastes
