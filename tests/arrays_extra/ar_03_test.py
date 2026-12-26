import importlib

def test_ar_03_imports():
    mod = importlib.import_module("src.algo_kit.arrays_extra.ar_03")
    assert mod is not None
