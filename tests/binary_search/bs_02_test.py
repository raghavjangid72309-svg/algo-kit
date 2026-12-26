import importlib

def test_bs_02_imports():
    mod = importlib.import_module("src.algo_kit.binary_search.bs_02")
    assert mod is not None
