def digital_root(n):
    return 0 if n == 0 else 1 + (abs(n) - 1) % 9
