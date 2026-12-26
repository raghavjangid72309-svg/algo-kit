def set_zeroes(matrix):
    m = [list(r) for r in matrix]; rows = len(m); cols = len(m[0]) if rows else 0
    zr = {i for i in range(rows) for j in range(cols) if m[i][j] == 0}
    zc = {j for i in range(rows) for j in range(cols) if m[i][j] == 0}
    for i in zr:
        for j in range(cols): m[i][j] = 0
    for j in zc:
        for i in range(rows): m[i][j] = 0
    return m
