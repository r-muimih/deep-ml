def ranking_score(scores, sick):
    # scores: the test's score for each patient, higher = more likely sick
    # sick: 1 if that patient is sick, 0 if healthy
    # return how well the scores rank sick above healthy:
    # 1 = perfect, 0.5 = coin flip, 0 = exactly backwards
    if len(scores) != len(sick):
        raise ValueError("scores and sick must be the same length")
    sick_scores = [s for s, y in zip(scores, sick) if y == 1]
    healthy_scores = [s for s, y in zip(scores, sick) if y == 0]
    if not sick_scores or not healthy_scores:
        raise ValueError("need at least one sick and one healthy patient")
    wins = 0.0
    for a in sick_scores:
        for b in healthy_scores:
            if a > b:
                wins += 1.0
            elif a == b:
                wins += 0.5   # a tie is a coin flip
    return wins / (len(sick_scores) * len(healthy_scores))
