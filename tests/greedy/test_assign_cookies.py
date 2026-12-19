from algo_kit.greedy.assign_cookies import find_content_children


def test_find_content_children() -> None:
    assert find_content_children([1, 2, 3], [1, 1]) == 1
    assert find_content_children([1, 2], [1, 2, 3]) == 2
