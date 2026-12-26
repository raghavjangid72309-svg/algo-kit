from algo_kit.graphs.union_find import UnionFind
def test_edge(): uf = UnionFind(3); assert uf.union(0, 1) and uf.find(0) == uf.find(1)
