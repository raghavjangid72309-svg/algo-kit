import importlib

def test_two_sum_imports():
    mod = importlib.import_module("src.algo_kit.arrays.two_sum")
    assert mod is not None
