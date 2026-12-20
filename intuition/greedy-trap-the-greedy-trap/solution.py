import math

def best_sentence(first_chances, second_chances):
    # first_chances[i]: chance the sentence starts with word i
    # second_chances[i][j]: chance word j comes next, after word i
    # return [i, j], the most likely sentence
    if len(first_chances) == 0 or len(second_chances) != len(first_chances):
        raise ValueError("need one row of second_chances per first word")

    def log(p):
        return math.log(p) if p > 0 else float("-inf")

    best, best_score = None, float("-inf")
    for i, p in enumerate(first_chances):
        for j, q in enumerate(second_chances[i]):
            score = log(p) + log(q)
            if best is None or score > best_score:   # ties go to the first pair found
                best, best_score = [i, j], score
    return best
