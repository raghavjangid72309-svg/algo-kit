def factorial(n):
    if n < 0: raise ValueError('n must be >= 0')
    out = 1
    for i in range(2, n + 1): out *= i
    return out
