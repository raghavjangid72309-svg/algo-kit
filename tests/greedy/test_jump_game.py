from algo_kit.greedy.jump_game import can_reach_end


def test_can_reach_end() -> None:
    assert can_reach_end([2, 3, 1, 1, 4]) is True
    assert can_reach_end([3, 2, 1, 0, 4]) is False
