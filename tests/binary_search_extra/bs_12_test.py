import importlib

def test_bs_12_imports():
    mod = importlib.import_module("src.algo_kit.binary_search_extra.bs_12")
    assert mod is not None
