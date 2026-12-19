from algo_kit.greedy.gas_station import can_complete_circuit


def test_can_complete_circuit() -> None:
    assert can_complete_circuit([1, 2, 3, 4, 5], [3, 4, 5, 1, 2]) == 3
    assert can_complete_circuit([2, 3, 4], [3, 4, 3]) == -1
