import importlib

def test_koko_bananas_imports():
    mod = importlib.import_module("src.algo_kit.binary_search.koko_bananas")
    assert mod is not None
