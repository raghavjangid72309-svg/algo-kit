import importlib

def test_contains_duplicate_imports():
    mod = importlib.import_module("src.algo_kit.arrays.contains_duplicate")
    assert mod is not None
