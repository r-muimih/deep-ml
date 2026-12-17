def expected_empty(customers, popularity):
    # customers: how many customers come in tonight
    # popularity: popularity[i] is the chance a customer picks table i (they add up to 1)
    # return how many tables nobody picks, on average
    if customers < 0:
        raise ValueError("customers must not be negative")
    if not popularity or any(p < 0 for p in popularity):
        raise ValueError("popularity must be non-empty and not negative")
    return sum((1 - p) ** customers for p in popularity)
