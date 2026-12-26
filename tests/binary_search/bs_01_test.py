import importlib

def test_bs_01_imports():
    mod = importlib.import_module("src.algo_kit.binary_search.bs_01")
    assert mod is not None
