import importlib

def test_bs_05_imports():
    mod = importlib.import_module("src.algo_kit.binary_search.bs_05")
    assert mod is not None
