import importlib

def test_min_rotated_imports():
    mod = importlib.import_module("src.algo_kit.binary_search.min_rotated")
    assert mod is not None
