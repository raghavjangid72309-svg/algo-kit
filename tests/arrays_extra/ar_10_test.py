import importlib

def test_ar_10_imports():
    mod = importlib.import_module("src.algo_kit.arrays_extra.ar_10")
    assert mod is not None
