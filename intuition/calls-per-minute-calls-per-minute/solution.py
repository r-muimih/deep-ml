import math

def chance_of_calls(rate, calls):
    # rate: how many calls the line gets in a minute, on average, e.g. 3 (may be a fraction, e.g. 0.5)
    # calls: how many calls you want in one minute, exactly
    # return the chance that a minute brings exactly that many calls
    if rate < 0:
        raise ValueError("rate must not be negative")
    if calls < 0 or calls != int(calls):
        raise ValueError("calls must be a whole number, at least 0")
    calls = int(calls)
    if rate == 0:
        return 1.0 if calls == 0 else 0.0  # a silent line never rings
    # work in logs so a big rate or count doesn't overflow
    return math.exp(-rate + calls * math.log(rate) - math.lgamma(calls + 1))
