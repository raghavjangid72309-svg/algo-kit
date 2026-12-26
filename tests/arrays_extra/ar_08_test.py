import importlib

def test_ar_08_imports():
    mod = importlib.import_module("src.algo_kit.arrays_extra.ar_08")
    assert mod is not None
