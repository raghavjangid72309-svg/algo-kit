import importlib

def test_search_insert_imports():
    mod = importlib.import_module("src.algo_kit.binary_search.search_insert")
    assert mod is not None
