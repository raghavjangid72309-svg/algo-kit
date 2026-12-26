from collections import deque
def bfs(graph, start):
    seen = {start}; q = deque([start]); order = []
    while q:
        u = q.popleft(); order.append(u)
        for v in graph.get(u, []):
            if v not in seen: seen.add(v); q.append(v)
    return order
