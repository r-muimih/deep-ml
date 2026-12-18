def target(correct, classes, doubt):
    # correct: the right class's number (0 is the first)
    # classes: how many classes there are
    # doubt: 0 to 1, how much of your belief to spread around
    # return the chance to train toward for each class
    if classes < 1 or not 0 <= correct < classes:
        raise ValueError("need classes >= 1 and 0 <= correct < classes")
    if not 0 <= doubt <= 1:
        raise ValueError("doubt must be between 0 and 1")
    share = doubt / classes
    return [(1 - doubt) + share if i == correct else share
            for i in range(classes)]
