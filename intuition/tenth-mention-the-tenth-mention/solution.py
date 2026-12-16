def about(times, page_length, average_length, enough):
    # times: how often the word appears on the page
    # page_length: words on this page, average_length: words on an average page
    # enough: after about this many mentions (on an average page) more barely matter
    # return 0 to 1: how much the page is about the word
    if page_length <= 0 or average_length <= 0 or enough <= 0:
        raise ValueError("page_length, average_length and enough must be positive")
    if times < 0:
        raise ValueError("times must not be negative")
    # mentions as they'd count on an average-length page
    effective = times * average_length / page_length
    return effective / (effective + enough)