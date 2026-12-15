import numpy as np

def similarity(search, doc):
    # search: what someone typed, doc: a document
    # both count words: [cat, dog, fish]
    # "cat cat fish" -> np.array([2., 0., 1.])
    # Return one number. Higher means more similar.
    search = np.asarray(search, dtype=float)
    doc = np.asarray(doc, dtype=float)
    if search.shape != doc.shape:
        raise ValueError("search and doc must count the same words")
    norms = np.linalg.norm(search) * np.linalg.norm(doc)
    if norms == 0:
        return 0.0  # an empty search or document matches nothing
    return float(search @ doc / norms)