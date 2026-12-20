def update(opinions, friends):
    # opinions: one number per person
    # friends: friends[i] lists the positions of person i's friends
    # return everyone's new opinion after hearing their friends (your own counts as one voice too)
    n = len(opinions)
    if len(friends) != n:
        raise ValueError("need one friends list per person")
    new = []
    for i in range(n):
        voices = [opinions[i]] + [opinions[j] for j in friends[i]]
        new.append(sum(voices) / len(voices))
    return new
