import importlib

def test_peak_element_imports():
    mod = importlib.import_module("src.algo_kit.binary_search.peak_element")
    assert mod is not None
