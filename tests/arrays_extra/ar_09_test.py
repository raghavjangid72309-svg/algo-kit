import importlib

def test_ar_09_imports():
    mod = importlib.import_module("src.algo_kit.arrays_extra.ar_09")
    assert mod is not None
