import importlib

def test_trapping_rain_water_imports():
    mod = importlib.import_module("src.algo_kit.arrays.trapping_rain_water")
    assert mod is not None
