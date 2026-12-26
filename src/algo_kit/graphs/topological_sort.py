from collections import deque
def topo_sort(nodes, edges):
    indeg = {u: 0 for u in nodes}; g = {u: [] for u in nodes}
    for u, v in edges: g[u].append(v); indeg[v] += 1
    q = deque([u for u in nodes if indeg[u] == 0]); out = []
    while q:
        u = q.popleft(); out.append(u)
        for v in g[u]:
            indeg[v] -= 1
            if indeg[v] == 0: q.append(v)
    return out
