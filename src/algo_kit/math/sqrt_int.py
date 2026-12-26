def isqrt_newton(n):
    if n < 0: raise ValueError('n must be >= 0')
    x = n; y = (x + 1) // 2
    while y < x: x = y; y = (x + n // x) // 2
    return x
