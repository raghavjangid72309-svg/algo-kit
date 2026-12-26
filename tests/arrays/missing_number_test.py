import importlib

def test_missing_number_imports():
    mod = importlib.import_module("src.algo_kit.arrays.missing_number")
    assert mod is not None
