import importlib

def test_bs_17_imports():
    mod = importlib.import_module("src.algo_kit.binary_search_extra.bs_17")
    assert mod is not None
