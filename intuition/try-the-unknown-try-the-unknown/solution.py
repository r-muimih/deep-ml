import math

def pick_machine(average_wins, plays, total_plays):
    # average_wins: each machine's average payout so far (0 if never played)
    # plays: how many times each machine has been played
    # total_plays: all plays so far
    # return the position of the machine to play next (0 = the first)
    if len(average_wins) == 0 or len(average_wins) != len(plays):
        raise ValueError("need one average and one play count per machine")
    # a machine never played has unlimited uncertainty: try it first
    for i, n in enumerate(plays):
        if n == 0:
            return i
    log_total = math.log(max(total_plays, 1))
    scores = [a + math.sqrt(2 * log_total / n) for a, n in zip(average_wins, plays)]
    return scores.index(max(scores))   # ties go to the first machine
