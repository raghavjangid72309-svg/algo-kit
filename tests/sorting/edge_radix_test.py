from algo_kit.sorting.radix_sort_nonneg import radix_sort
def test_edge(): assert radix_sort([170, 45, 75, 90, 802, 24, 2, 66]) == [2, 24, 45, 66, 75, 90, 170, 802]
