import importlib

def test_ar_06_imports():
    mod = importlib.import_module("src.algo_kit.arrays_extra.ar_06")
    assert mod is not None
