def rotate_90(matrix):
    return [list(row) for row in zip(*matrix[::-1])]
