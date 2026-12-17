def expected_boxes(toys, have):
    # toys: how many different toys the set has, each as likely to be in a box
    # have: how many different toys you have so far
    # return how many more boxes you'll buy, on average, to complete the set
    if toys < 0 or have < 0 or have > toys:
        raise ValueError("need 0 <= have <= toys")
    return sum(toys / (toys - k) for k in range(have, toys))
