def merge_once(tokens):
    # tokens: a list of symbols, like ["h", "u", "g", "_", "p", "u", "g"]
    # glue ONE kind of neighbour pair into a new symbol, everywhere it fits
    # return the new list of symbols
    n = len(tokens)
    if n < 2:
        return list(tokens)

    # candidate pairs, in order of first appearance
    first_seen = {}
    for i in range(n - 1):
        first_seen.setdefault((tokens[i], tokens[i + 1]), i)

    def merges(pair):
        # how many times a left-to-right merge really glues this pair
        count = 0
        i = 0
        while i < n - 1:
            if (tokens[i], tokens[i + 1]) == pair:
                count += 1
                i += 2
            else:
                i += 1
        return count

    # most merges wins; ties go to the pair that appears first in the text
    best = max(first_seen, key=lambda p: (merges(p), -first_seen[p]))

    out = []
    i = 0
    while i < n:
        if i < n - 1 and (tokens[i], tokens[i + 1]) == best:
            out.append(tokens[i] + tokens[i + 1])
            i += 2
        else:
            out.append(tokens[i])
            i += 1
    return out