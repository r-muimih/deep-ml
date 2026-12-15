def typos(a, b):
    # a: the word that was typed, e.g. "kiten"
    # b: a dictionary word to compare it with, e.g. "kitten"
    # return the fewest single-letter fixes (replace one letter, insert one, or delete one) that turn a into b
    previous = list(range(len(b) + 1))  # turning "" into the first j letters of b: j insertions
    for i, ch_a in enumerate(a, start=1):
        current = [i]  # turning the first i letters of a into "": i deletions
        for j, ch_b in enumerate(b, start=1):
            if ch_a == ch_b:
                current.append(previous[j - 1])  # letters match: no fix needed
            else:
                current.append(1 + min(
                    previous[j - 1],  # replace
                    previous[j],      # delete from a
                    current[j - 1],   # insert into a
                ))
        previous = current
    return previous[-1]
