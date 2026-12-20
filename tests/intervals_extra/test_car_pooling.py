from algo_kit.intervals_extra.car_pooling import car_pooling
def test_car_pooling() -> None:
    assert car_pooling([(2, 1, 5), (3, 3, 7)], 4) is False
    assert car_pooling([(2, 1, 5), (3, 3, 7)], 5) is True
