import importlib

def test_ar_05_imports():
    mod = importlib.import_module("src.algo_kit.arrays_extra.ar_05")
    assert mod is not None
