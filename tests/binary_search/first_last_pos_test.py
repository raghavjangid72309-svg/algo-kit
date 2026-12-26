import importlib

def test_first_last_pos_imports():
    mod = importlib.import_module("src.algo_kit.binary_search.first_last_pos")
    assert mod is not None
