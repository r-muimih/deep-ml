import math

def bell_for_sum(dice, sides):
    # dice: how many dice are rolled and added up
    # sides: how many sides each die has, numbered 1 to sides
    # return [centre, width]: the mean of the total and its standard deviation
    if dice < 0 or sides < 1:
        raise ValueError("need dice >= 0 and sides >= 1")
    centre = dice * (sides + 1) / 2
    variance = dice * (sides ** 2 - 1) / 12
    return [centre, math.sqrt(variance)]
