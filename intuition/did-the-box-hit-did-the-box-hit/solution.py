def overlap(box, truth):
    # box: the detector's box, [left, top, right, bottom] in squares from the photo's top-left corner
    # truth: the true box around the thing, the same way
    # return how good the box is: 1 when it's spot on, 0 when it misses completely
    l1, t1, r1, b1 = box
    l2, t2, r2, b2 = truth
    # the shared region is itself a box; its width or height is 0 if they don't meet
    shared_w = max(0, min(r1, r2) - max(l1, l2))
    shared_h = max(0, min(b1, b2) - max(t1, t2))
    shared = shared_w * shared_h
    area1 = max(0, r1 - l1) * max(0, b1 - t1)
    area2 = max(0, r2 - l2) * max(0, b2 - t2)
    union = area1 + area2 - shared
    if union == 0:
        return 0.0   # two empty boxes: nothing to compare
    return shared / union
