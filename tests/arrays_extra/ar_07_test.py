import importlib

def test_ar_07_imports():
    mod = importlib.import_module("src.algo_kit.arrays_extra.ar_07")
    assert mod is not None
