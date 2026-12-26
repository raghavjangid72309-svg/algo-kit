import importlib

def test_subarray_sum_k_imports():
    mod = importlib.import_module("src.algo_kit.arrays.subarray_sum_k")
    assert mod is not None
