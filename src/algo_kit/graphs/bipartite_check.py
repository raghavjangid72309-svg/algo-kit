from collections import deque
def is_bipartite(n, adj):
    color = {}
    for s in range(n):
        if s in color: continue
        color[s] = 0; q = deque([s])
        while q:
            u = q.popleft()
            for v in adj.get(u, []):
                if v not in color: color[v] = 1 - color[u]; q.append(v)
                elif color[v] == color[u]: return False
    return True
