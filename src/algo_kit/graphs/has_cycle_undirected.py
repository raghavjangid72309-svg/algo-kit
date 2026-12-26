def has_cycle(n, edges):
    adj = {i: [] for i in range(n)}
    for u, v in edges: adj[u].append(v); adj[v].append(u)
    seen = set()
    for s in range(n):
        if s in seen: continue
        stack = [(s, -1)]
        while stack:
            u, parent = stack.pop()
            if u in seen: return True
            seen.add(u)
            for v in adj[u]:
                if v != parent and v not in seen: stack.append((v, u))
    return False
