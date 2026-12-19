from algo_kit.intervals.rooms import min_meeting_rooms


def test_min_meeting_rooms() -> None:
    assert min_meeting_rooms([(0, 30), (5, 10), (15, 20)]) == 2
    assert min_meeting_rooms([(7, 10), (2, 4)]) == 1
    assert min_meeting_rooms([]) == 0
