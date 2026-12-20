def compress(change):
    # change: a list of rows, every row the same pattern times some amount
    # return [column, row] with change[i][j] == column[i] * row[j]
    n = len(change)
    if n == 0:
        return [[], []]
    width = len(change[0])
    if any(len(r) != width for r in change):
        raise ValueError("all rows must have the same length")
    # the pattern: the first row that isn't all zeros
    pattern = next((r for r in change if any(x != 0 for x in r)), None)
    if pattern is None:
        return [[0.0] * n, [0.0] * width]   # an all-zero change
    # a column where the pattern is clearly nonzero, for a stable ratio
    k = max(range(width), key=lambda j: abs(pattern[j]))
    row = list(pattern)
    column = [r[k] / pattern[k] for r in change]
    return [column, row]
