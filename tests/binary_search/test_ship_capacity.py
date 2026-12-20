from algo_kit.binary_search.ship_capacity import ship_within_days

def test_ship_within_days() -> None:
    assert ship_within_days([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5) == 15
