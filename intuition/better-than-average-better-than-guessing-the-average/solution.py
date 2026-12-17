def fit_score(actual, predicted):
    # actual, predicted: one number per day
    # return 1 for perfect, 0 for no better than always guessing the average
    n = len(actual)
    if n == 0 or n != len(predicted):
        raise ValueError("actual and predicted must be non-empty and the same length")
    mean = sum(actual) / n
    model_error = sum((a - p) ** 2 for a, p in zip(actual, predicted))
    baseline_error = sum((a - mean) ** 2 for a in actual)
    if baseline_error == 0:
        # every day had the same sales: the baseline is already perfect
        return 1.0 if model_error == 0 else 0.0
    return 1 - model_error / baseline_error
