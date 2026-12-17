def chance_shared(people, days):
    # people: how many people are in the room
    # days: how many equally likely birthdays there are (365 on Earth)
    # return the chance, from 0 to 1, that at least two of them share a birthday
    if people < 0 or days < 1:
        raise ValueError("people must not be negative and days must be at least 1")
    if people > days:
        return 1.0  # pigeonhole: more people than days forces a shared birthday
    all_different = 1.0
    for k in range(people):
        all_different *= (days - k) / days
    return 1 - all_different
