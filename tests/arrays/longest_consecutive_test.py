import importlib

def test_longest_consecutive_imports():
    mod = importlib.import_module("src.algo_kit.arrays.longest_consecutive")
    assert mod is not None
