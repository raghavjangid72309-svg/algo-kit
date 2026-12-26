import importlib

def test_bs_04_imports():
    mod = importlib.import_module("src.algo_kit.binary_search.bs_04")
    assert mod is not None
