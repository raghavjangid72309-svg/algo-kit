import importlib

def test_rotate_array_imports():
    mod = importlib.import_module("src.algo_kit.arrays.rotate_array")
    assert mod is not None
