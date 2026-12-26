import importlib

def test_rotate_imports():
    mod = importlib.import_module("src.algo_kit.arrays.rotate")
    assert mod is not None
