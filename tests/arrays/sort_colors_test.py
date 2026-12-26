import importlib

def test_sort_colors_imports():
    mod = importlib.import_module("src.algo_kit.arrays.sort_colors")
    assert mod is not None
