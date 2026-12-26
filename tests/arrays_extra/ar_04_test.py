import importlib

def test_ar_04_imports():
    mod = importlib.import_module("src.algo_kit.arrays_extra.ar_04")
    assert mod is not None
