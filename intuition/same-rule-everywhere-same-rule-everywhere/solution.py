def blur(row):
    # row: pixel brightnesses, left to right
    # return one value per pixel that has both neighbours
    # (len(row) - 2 of them)
    return [(row[i - 1] + row[i] + row[i + 1]) / 3
            for i in range(1, len(row) - 1)]
