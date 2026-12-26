from collections import deque
def shortest_path_bfs(adj, start, goal):
    if start == goal: return 0
    seen = {start}; q = deque([(start, 0)])
    while q:
        u, d = q.popleft()
        for v in adj.get(u, []):
            if v == goal: return d + 1
            if v not in seen: seen.add(v); q.append((v, d + 1))
    return -1
