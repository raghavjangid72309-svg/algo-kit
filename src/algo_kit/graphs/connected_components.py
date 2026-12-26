def count_components(nodes, adj):
    seen = set(); c = 0
    for u in nodes:
        if u in seen: continue
        c += 1; st = [u]
        while st:
            x = st.pop()
            if x in seen: continue
            seen.add(x); st.extend(adj.get(x, []))
    return c
