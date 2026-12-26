import importlib

def test_bs_08_imports():
    mod = importlib.import_module("src.algo_kit.binary_search.bs_08")
    assert mod is not None
