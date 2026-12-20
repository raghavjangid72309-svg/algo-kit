from algo_kit.heap_pq.hp_01 import solve


def test_hp_01() -> None:
    assert solve([5, 1, 4], 2) == [1, 4]
