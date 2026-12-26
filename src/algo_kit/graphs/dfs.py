def dfs(graph, start):
    seen = set(); order = []
    def go(u):
        seen.add(u); order.append(u)
        for v in graph.get(u, []):
            if v not in seen: go(v)
    go(start)
    return order
