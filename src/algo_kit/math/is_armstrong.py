def is_armstrong(n):
    if n < 0: return False
    digits = [int(d) for d in str(n)]; p = len(digits)
    return sum(d ** p for d in digits) == n
