import importlib

def test_ship_capacity_imports():
    mod = importlib.import_module("src.algo_kit.binary_search.ship_capacity")
    assert mod is not None
