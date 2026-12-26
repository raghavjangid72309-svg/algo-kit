import importlib

def test_merge_intervals_imports():
    mod = importlib.import_module("src.algo_kit.arrays.merge_intervals")
    assert mod is not None
