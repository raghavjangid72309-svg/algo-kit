def hamming_distance(a, b):
    if len(a) != len(b): raise ValueError('equal length required')
    return sum(x != y for x, y in zip(a, b))
