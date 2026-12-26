import importlib

def test_bs_15_imports():
    mod = importlib.import_module("src.algo_kit.binary_search_extra.bs_15")
    assert mod is not None
