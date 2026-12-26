from algo_kit.sorting.merge_sort import merge_sort
def test_edge(): assert merge_sort([]) == [] and merge_sort([5, 1, 4, 2]) == [1, 2, 4, 5]
