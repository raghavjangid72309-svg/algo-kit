import importlib

def test_sliding_window_max_sum_imports():
    mod = importlib.import_module("src.algo_kit.arrays.sliding_window_max_sum")
    assert mod is not None
