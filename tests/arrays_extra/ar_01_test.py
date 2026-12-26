import importlib

def test_ar_01_imports():
    mod = importlib.import_module("src.algo_kit.arrays_extra.ar_01")
    assert mod is not None
