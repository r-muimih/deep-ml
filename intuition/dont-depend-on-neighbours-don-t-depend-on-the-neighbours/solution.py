def normalize(batch):
    # batch: a list of examples, each a list of one layer's outputs
    # return the batch rescaled to a standard size, same shape
    result = []
    for example in batch:
        n = len(example)
        if n == 0:
            result.append([])
            continue
        mean = sum(example) / n
        variance = sum((x - mean) ** 2 for x in example) / n
        std = variance ** 0.5
        if std == 0:
            result.append([0.0] * n)   # all numbers equal: nothing to stand out
        else:
            result.append([(x - mean) / std for x in example])
    return result