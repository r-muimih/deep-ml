def typical(values):
    # values: each friend's order
    # return the fair share each friend pays
    if not values:
        raise ValueError("values must not be empty")
    return sum(values) / len(values)