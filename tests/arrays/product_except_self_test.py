import importlib

def test_product_except_self_imports():
    mod = importlib.import_module("src.algo_kit.arrays.product_except_self")
    assert mod is not None
