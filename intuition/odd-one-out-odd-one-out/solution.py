import numpy as np

def oddness(value, readings):
    # value: one reading to judge
    # readings: every sensor's reading, value included
    # return how unusual value is (0 = typical)
    readings = np.asarray(readings, dtype=float)
    if readings.size == 0:
        raise ValueError("readings must not be empty")
    centre = np.median(readings)
    gap = 1.4826 * np.median(np.abs(readings - centre))
    if gap == 0:
        # more than half the sensors agree exactly; fall back to the average gap
        gap = 1.2533 * np.mean(np.abs(readings - centre))
    if gap == 0:
        return 0.0 if value == centre else float("inf")
    return float(abs(value - centre) / gap)