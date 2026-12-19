"""Sieve of Eratosthenes."""

from __future__ import annotations


def primes_up_to(limit: int) -> list[int]:
    """Return all prime numbers <= limit."""
    if limit < 2:
        return []
    is_prime = [True] * (limit + 1)
    is_prime[0] = is_prime[1] = False
    for num in range(2, int(limit**0.5) + 1):
        if is_prime[num]:
            for multiple in range(num * num, limit + 1, num):
                is_prime[multiple] = False
    return [i for i, flag in enumerate(is_prime) if flag]
