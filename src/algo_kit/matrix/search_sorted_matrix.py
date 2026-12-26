def search_matrix(matrix, target):
    if not matrix or not matrix[0]: return False
    r, c = 0, len(matrix[0]) - 1
    while r < len(matrix) and c >= 0:
        val = matrix[r][c]
        if val == target: return True
        if val > target: c -= 1
        else: r += 1
    return False
