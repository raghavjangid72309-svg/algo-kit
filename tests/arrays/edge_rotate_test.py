from algo_kit.arrays.rotate_array import rotate
def test_edge(): assert rotate([], 3) == [] and rotate([1, 2, 3], 4) == [3, 1, 2]
