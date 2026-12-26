from collections import deque
def can_finish(num_courses, prerequisites):
    indeg = [0] * num_courses; adj = [[] for _ in range(num_courses)]
    for dest, src in prerequisites: adj[src].append(dest); indeg[dest] += 1
    q = deque([i for i in range(num_courses) if indeg[i] == 0]); taken = 0
    while q:
        u = q.popleft(); taken += 1
        for v in adj[u]:
            indeg[v] -= 1
            if indeg[v] == 0: q.append(v)
    return taken == num_courses
