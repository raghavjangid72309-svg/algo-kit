def ncr(n, r):
    if r < 0 or r > n: return 0
    r = min(r, n - r); num = den = 1
    for i in range(r): num *= (n - i); den *= (i + 1)
    return num // den
