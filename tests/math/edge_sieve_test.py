from algo_kit.math.sieve import sieve
def test_edge(): assert sieve(1) == [] and sieve(10) == [2, 3, 5, 7]
