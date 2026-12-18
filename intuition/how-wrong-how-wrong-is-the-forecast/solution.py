def wrongness(forecast, actual):
    # forecast, actual: temperatures, one per day
    # return how wrong the forecast was (0 = perfect)
    n = len(forecast)
    if n == 0 or n != len(actual):
        raise ValueError("forecast and actual must be non-empty and the same length")
    return sum((f - a) ** 2 for f, a in zip(forecast, actual)) / n