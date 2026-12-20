from algo_kit.two_pointers.container_water import max_area


def test_max_area_standard() -> None:
    assert max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49


def test_max_area_edge_cases() -> None:
    assert max_area([1, 1]) == 1
    assert max_area([]) == 0
    assert max_area([5]) == 0
