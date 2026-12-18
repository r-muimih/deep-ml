def big_batch_slope(batch_slopes, batch_sizes):
    # batch_slopes: each small batch's AVERAGE slope over its photos
    # batch_sizes: how many photos were in each small batch
    # return the slope one big batch of all those photos would give
    if not batch_slopes or len(batch_slopes) != len(batch_sizes):
        raise ValueError("batch_slopes and batch_sizes must be non-empty and the same length")
    if any(n < 0 for n in batch_sizes):
        raise ValueError("batch sizes must not be negative")
    total = sum(batch_sizes)
    if total == 0:
        raise ValueError("there must be at least one photo")
    return sum(s * n for s, n in zip(batch_slopes, batch_sizes)) / total
