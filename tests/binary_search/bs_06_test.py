import importlib

def test_bs_06_imports():
    mod = importlib.import_module("src.algo_kit.binary_search.bs_06")
    assert mod is not None
