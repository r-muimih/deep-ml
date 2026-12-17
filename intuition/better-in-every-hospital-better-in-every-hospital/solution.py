def treatment_effect(hospitals):
    # hospitals: one row per hospital, [treated_recovered, treated_total, untreated_recovered, untreated_total] (a list of lists)
    # return how much the treatment changes the recovery rate, e.g. 0.1 for 10 points better, -0.1 for worse
    if not hospitals:
        raise ValueError("hospitals must not be empty")
    everyone = sum(tt + ut for _, tt, _, ut in hospitals)
    if everyone == 0:
        raise ValueError("no patients")
    effect = 0.0
    for tr, tt, ur, ut in hospitals:
        if tt == 0 or ut == 0:
            raise ValueError("each hospital needs treated and untreated patients")
        effect += (tt + ut) / everyone * (tr / tt - ur / ut)
    return effect
