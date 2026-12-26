import importlib

def test_majority_element_imports():
    mod = importlib.import_module("src.algo_kit.arrays.majority_element")
    assert mod is not None
