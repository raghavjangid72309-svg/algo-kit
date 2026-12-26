from algo_kit.graphs.bfs import bfs
def test_edge(): assert bfs({0: [1, 2], 1: [3]}, 0) == [0, 1, 2, 3]
