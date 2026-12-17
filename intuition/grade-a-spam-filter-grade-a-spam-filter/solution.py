def filter_score(precision, recall):
    # precision: share of flagged emails that really are spam
    # recall: share of all spam that got flagged
    # return one score from 0 (useless) to 1 (perfect)
    if not 0 <= precision <= 1 or not 0 <= recall <= 1:
        raise ValueError("precision and recall must be between 0 and 1")
    if precision + recall == 0:
        return 0.0  # catches nothing correctly
    return 2 * precision * recall / (precision + recall)