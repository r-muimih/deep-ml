import math

def weight_size(inputs_per_unit, relu):
    # inputs_per_unit: how many inputs each unit adds up
    # relu: True when a ReLU follows every layer
    # return how big the random starting weights should be, e.g. 0.5
    if inputs_per_unit < 1:
        raise ValueError("inputs_per_unit must be at least 1")
    gain = 2.0 if relu else 1.0
    return math.sqrt(gain / inputs_per_unit)