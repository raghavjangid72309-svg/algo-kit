from algo_kit.prefix_sum.product_prefix import prefix_products

def test_prefix_products() -> None:
    assert prefix_products([2, 3, 4]) == [1, 2, 6, 24]
    assert prefix_products([2, 3, 4], mod=5) == [1, 2, 1, 4]
