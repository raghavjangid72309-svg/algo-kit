import importlib

def test_move_zeroes_imports():
    mod = importlib.import_module("src.algo_kit.arrays.move_zeroes")
    assert mod is not None
