from algo_kit.heap_pq.reorganize_string import reorganize_string
def test_reorganize_string() -> None:
    assert reorganize_string("aab") == "aba"
    assert reorganize_string("aaab") == ""
