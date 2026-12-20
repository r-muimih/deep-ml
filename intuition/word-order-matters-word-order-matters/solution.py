import math

def position_tag(position, length):
    # position: where the word is (0 = the first word)
    # length: how many words the sentence has
    # return a list of numbers (at most 16) to add to that word
    if length < 1 or not 0 <= position < length:
        raise ValueError("position must be a word of the sentence")
    size = 16
    tag = []
    for i in range(size // 2):
        speed = 1 / 10000 ** (2 * i / size)   # 1, 0.316, 0.1, ... down to about 0.0003
        angle = position * speed
        tag.append(math.sin(angle))
        tag.append(math.cos(angle))
    return tag
