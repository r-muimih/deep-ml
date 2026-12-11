def typical_person(salaries):
    # salaries: one number per person in the room, in thousands
    # return the salary of a typical person
    if not salaries:
        raise ValueError("salaries must not be empty")
    ordered = sorted(salaries)
    n = len(ordered)
    mid = n // 2
    if n % 2 == 1:
        return float(ordered[mid])
    return (ordered[mid - 1] + ordered[mid]) / 2