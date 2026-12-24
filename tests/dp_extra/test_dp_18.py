from algo_kit.dp_extra.dp_18 import matrix_chain_min_ops


def test_dp_18() -> None:
    assert matrix_chain_min_ops([40, 20, 30, 10, 30]) == 26000
