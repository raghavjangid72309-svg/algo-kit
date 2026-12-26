from algo_kit.graphs.shortest_path_unweighted import shortest_path_bfs
def test_edge(): assert shortest_path_bfs({0: [1], 1: [2]}, 0, 2) == 2
