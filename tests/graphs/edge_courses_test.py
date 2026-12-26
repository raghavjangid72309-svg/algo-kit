from algo_kit.graphs.course_schedule import can_finish
def test_edge(): assert can_finish(2, [[1, 0]]) is True and can_finish(2, [[1, 0], [0, 1]]) is False
