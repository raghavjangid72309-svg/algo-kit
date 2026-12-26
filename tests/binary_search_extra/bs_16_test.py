import importlib

def test_bs_16_imports():
    mod = importlib.import_module("src.algo_kit.binary_search_extra.bs_16")
    assert mod is not None
