def selection_sort(nums):
    a = list(nums); n = len(a)
    for i in range(n):
        m = min(range(i, n), key=a.__getitem__)
        a[i], a[m] = a[m], a[i]
    return a
