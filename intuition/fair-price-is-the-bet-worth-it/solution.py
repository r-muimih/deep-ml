def fair_price(payouts, chances):
    # payouts: what each outcome pays, e.g. [100, 0]
    # chances: how likely each outcome is, e.g. [0.1, 0.9] (they add up to 1)
    # return what is fair to pay to play once
    if not payouts or len(payouts) != len(chances):
        raise ValueError("payouts and chances must be non-empty and the same length")
    if any(c < 0 for c in chances):
        raise ValueError("chances must not be negative")
    return sum(p * c for p, c in zip(payouts, chances))
