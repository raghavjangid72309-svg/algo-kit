from collections import defaultdict
def group_anagrams(words):
    g = defaultdict(list)
    for w in words: g[''.join(sorted(w))].append(w)
    return list(g.values())
