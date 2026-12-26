import heapq
def dijkstra(adj, start):
    dist = {start: 0}; pq = [(0, start)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist.get(u, float('inf')): continue
        for v, w in adj.get(u, []):
            nd = d + w
            if nd < dist.get(v, float('inf')): dist[v] = nd; heapq.heappush(pq, (nd, v))
    return dist
