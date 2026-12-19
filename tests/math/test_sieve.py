from algo_kit.math.sieve import primes_up_to


def test_primes_up_to() -> None:
    assert primes_up_to(10) == [2, 3, 5, 7]
    assert primes_up_to(1) == []
