from algo_kit.dp.edit_distance import edit_distance


def test_edit_distance_cases() -> None:
    assert edit_distance("", "abc") == 3
    assert edit_distance("kitten", "sitting") == 3
    assert edit_distance("same", "same") == 0
