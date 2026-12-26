from algo_kit.search.binary_search import binary_search
def test_edge(): assert binary_search([], 1) == -1 and binary_search([1, 3, 5], 5) == 2
