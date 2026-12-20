from algo_kit.binary_search.koko_bananas import min_eating_speed

def test_min_eating_speed() -> None:
    assert min_eating_speed([3, 6, 7, 11], 8) == 4
