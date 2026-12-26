import importlib

def test_ar_02_imports():
    mod = importlib.import_module("src.algo_kit.arrays_extra.ar_02")
    assert mod is not None
