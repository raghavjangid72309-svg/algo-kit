def count_palindromes(s):
    n = len(s); total = 0
    for center in range(n):
        for l, r in ((center, center), (center, center + 1)):
            while l >= 0 and r < n and s[l] == s[r]:
                total += 1; l -= 1; r += 1
    return total
