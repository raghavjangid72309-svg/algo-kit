import importlib

def test_prefix_sum_imports():
    mod = importlib.import_module("src.algo_kit.arrays.prefix_sum")
    assert mod is not None
