import importlib

def test_bs_07_imports():
    mod = importlib.import_module("src.algo_kit.binary_search.bs_07")
    assert mod is not None
