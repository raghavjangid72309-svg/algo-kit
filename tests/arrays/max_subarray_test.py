import importlib

def test_max_subarray_imports():
    mod = importlib.import_module("src.algo_kit.arrays.max_subarray")
    assert mod is not None
