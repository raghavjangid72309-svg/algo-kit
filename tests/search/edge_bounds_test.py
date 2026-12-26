from algo_kit.search.lower_bound import lower_bound
from algo_kit.search.upper_bound import upper_bound
def test_edge(): assert lower_bound([1, 2, 2, 4], 2) == 1 and upper_bound([1, 2, 2, 4], 2) == 3
