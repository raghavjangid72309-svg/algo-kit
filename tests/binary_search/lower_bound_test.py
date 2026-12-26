import importlib

def test_lower_bound_imports():
    mod = importlib.import_module("src.algo_kit.binary_search.lower_bound")
    assert mod is not None
