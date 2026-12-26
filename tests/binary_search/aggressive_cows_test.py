import importlib

def test_aggressive_cows_imports():
    mod = importlib.import_module("src.algo_kit.binary_search.aggressive_cows")
    assert mod is not None
