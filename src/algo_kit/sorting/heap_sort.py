import heapq
def heap_sort(nums):
    h = list(nums); heapq.heapify(h)
    return [heapq.heappop(h) for _ in range(len(h))]
