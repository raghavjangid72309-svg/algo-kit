import importlib

def test_two_pointers_pair_imports():
    mod = importlib.import_module("src.algo_kit.arrays.two_pointers_pair")
    assert mod is not None
