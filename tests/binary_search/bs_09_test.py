import importlib

def test_bs_09_imports():
    mod = importlib.import_module("src.algo_kit.binary_search.bs_09")
    assert mod is not None
