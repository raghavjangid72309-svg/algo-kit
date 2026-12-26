from algo_kit.math.is_prime import is_prime
def test_edge(): assert [n for n in range(10) if is_prime(n)] == [2, 3, 5, 7]
