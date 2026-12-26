def length_of_longest_substring(s):
    seen = {}; l = best = 0
    for r, ch in enumerate(s):
        if ch in seen and seen[ch] >= l: l = seen[ch] + 1
        seen[ch] = r; best = max(best, r - l + 1)
    return best
