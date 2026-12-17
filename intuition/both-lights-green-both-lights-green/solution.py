def chance_both(log):
    # log: a list of days, each [first_green, second_green]: 1 if that light was green that day, 0 if not
    # return the chance that both lights are green on a day
    if not log:
        raise ValueError("log must not be empty")
    both = sum(1 for first, second in log if first == 1 and second == 1)
    return both / len(log)