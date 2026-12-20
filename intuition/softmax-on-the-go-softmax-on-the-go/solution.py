import math

def update(state, score):
    # state: [biggest score so far, total of exp(s - biggest)], or None at the start
    # score: the score that just arrived
    # return the new state
    if state is None:
        return [score, 1.0]              # the first score is its own biggest: exp(0) = 1
    biggest, total = state
    if score <= biggest:
        return [biggest, total + math.exp(score - biggest)]
    # a new biggest: shrink the old total to the new reference point, then add the new score's 1
    return [score, total * math.exp(biggest - score) + 1.0]
