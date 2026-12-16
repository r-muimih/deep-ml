def encode(color, all_colors):
    # color: one of all_colors, e.g. "green"
    # all_colors: every color there is, e.g. ["red", "green", "blue"]
    # return a list of numbers for this color
    if color not in all_colors:
        raise ValueError(f"unknown color: {color!r}")
    return [1 if c == color else 0 for c in all_colors]
