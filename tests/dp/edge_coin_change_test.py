from algo_kit.dp.coin_change import coin_change
def test_edge(): assert coin_change([1, 2, 5], 11) == 3 and coin_change([2], 3) == -1
