def threshold(tests, overall):
    # tests: how many separate tests you run
    # overall: the chance of ANY false alarm you can live with, e.g. 0.05
    # return the threshold to use for each test
    if tests < 1 or tests != int(tests):
        raise ValueError("tests must be a whole number, at least 1")
    if not 0 <= overall <= 1:
        raise ValueError("overall must be between 0 and 1")
    return 1 - (1 - overall) ** (1 / tests)
