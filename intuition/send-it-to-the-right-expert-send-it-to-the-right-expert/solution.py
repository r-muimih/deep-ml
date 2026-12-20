import numpy as np

def route(scores, capacity):
    # scores: one row per word, one score per expert (a numpy array, 8 x 8); higher suits better
    # capacity: the most words one expert can take
    # return one row per word: a weight for each expert, 0 for those it doesn't visit, adding up to 1
    scores = np.asarray(scores, dtype=float)
    if scores.ndim != 2:
        raise ValueError("scores must be words x experts")
    words, experts = scores.shape
    per_word = min(2, experts)

    # every (word, expert) pair, best score first; ties go to the lower word, then expert
    pairs = sorted(((w, e) for w in range(words) for e in range(experts)),
                   key=lambda p: (-scores[p], p[0], p[1]))

    visits = [[] for _ in range(words)]
    load = [0] * experts
    for w, e in pairs:
        if len(visits[w]) < per_word and load[e] < capacity:
            visits[w].append(e)
            load[e] += 1

    out = np.zeros((words, experts))
    for w, chosen in enumerate(visits):
        if not chosen:
            continue                      # no expert had room: this word skips the layer
        s = scores[w, chosen]
        s = np.exp(s - s.max())           # softmax over just the visited experts
        out[w, chosen] = s / s.sum()
    return out
