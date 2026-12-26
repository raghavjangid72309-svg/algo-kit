def spiral_order(matrix):
    m = [list(r) for r in matrix]; out = []
    while m:
        out += m.pop(0)
        if m and m[0]: out += [r.pop() for r in m]
        if m: out += m.pop()[::-1]
        if m and m[0]: out += [r.pop(0) for r in m[::-1]]
    return out
