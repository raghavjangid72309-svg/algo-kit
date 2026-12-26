import importlib

def test_rotated_search_imports():
    mod = importlib.import_module("src.algo_kit.binary_search.rotated_search")
    assert mod is not None
