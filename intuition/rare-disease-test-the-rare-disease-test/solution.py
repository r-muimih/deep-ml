def chance_sick(base_rate, catch_rate, false_alarm_rate):
    # base_rate: share of people who have the disease
    # catch_rate: chance a sick person tests positive
    # false_alarm_rate: chance a healthy person tests positive
    # someone tested positive: return the chance they are sick
    for r in (base_rate, catch_rate, false_alarm_rate):
        if not 0 <= r <= 1:
            raise ValueError("rates must be between 0 and 1")
    sick_positive = base_rate * catch_rate
    healthy_positive = (1 - base_rate) * false_alarm_rate
    total_positive = sick_positive + healthy_positive
    if total_positive == 0:
        raise ValueError("a positive test is impossible with these rates")
    return sick_positive / total_positive
