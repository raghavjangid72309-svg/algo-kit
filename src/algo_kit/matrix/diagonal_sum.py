def diagonal_sum(matrix):
    n = len(matrix)
    s = sum(matrix[i][i] + matrix[i][n - 1 - i] for i in range(n))
    return s - (matrix[n // 2][n // 2] if n % 2 else 0)
