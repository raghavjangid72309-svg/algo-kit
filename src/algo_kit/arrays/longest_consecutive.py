def longest_consecutive(nums):
    s = set(nums); best = 0
    for x in s:
        if x - 1 not in s:
            cur = 1
            while x + cur in s: cur += 1
            best = max(best, cur)
    return best
