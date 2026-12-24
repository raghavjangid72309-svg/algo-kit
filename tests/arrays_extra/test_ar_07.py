from algo_kit.arrays_extra.ar_07 import num_subarray_product_less_than_k


def test_ar_07() -> None:
    assert num_subarray_product_less_than_k([10, 5, 2, 6], 100) == 8
    assert num_subarray_product_less_than_k([1, 2, 3], 0) == 0
