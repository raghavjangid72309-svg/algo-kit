from algo_kit.arrays_extra.ar_04 import equilibrium_index


def test_ar_04() -> None:
    assert equilibrium_index([-7, 1, 5, 2, -4, 3, 0]) == 3
    assert equilibrium_index([1, 2, 3]) == -1
