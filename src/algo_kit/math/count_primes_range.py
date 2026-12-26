def primes_in_range(lo, hi):
    if hi < 2 or lo > hi: return []
    sieve = [True] * (hi + 1)
    sieve[:2] = [False, False]
    for i in range(2, int(hi ** 0.5) + 1):
        if sieve[i]:
            for j in range(i * i, hi + 1, i): sieve[j] = False
    return [x for x in range(max(2, lo), hi + 1) if sieve[x]]
