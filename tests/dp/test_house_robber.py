from algo_kit.dp.house_robber import rob_houses


def test_rob_houses() -> None:
    assert rob_houses([1, 2, 3, 1]) == 4
    assert rob_houses([2, 7, 9, 3, 1]) == 12
    assert rob_houses([]) == 0
