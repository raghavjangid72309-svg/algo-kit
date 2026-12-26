def radix_sort(nums):
    if not nums: return []
    arr = list(nums); exp = 1; mx = max(arr)
    while mx // exp > 0:
        buckets = [[] for _ in range(10)]
        for x in arr: buckets[(x // exp) % 10].append(x)
        arr = [x for b in buckets for x in b]
        exp *= 10
    return arr
