"""
pytest-style testing: plain `assert` statements and fixtures instead of
unittest's TestCase classes and assertX() methods. pytest is a third-party
library and the most widely used test runner in the Python ecosystem.

Setup:
    pip install pytest

Run with pytest (recommended, gives much nicer output than running directly):
    pytest 12_unit_testing_pytest_style.py -v

This file is ALSO safe to run directly with `python 12_unit_testing_pytest_style.py`
-- the __main__ block below calls the test functions manually and reports
pass/fail with plain prints, so you can see the concept even without pytest
installed.
"""


# ---------------------------------------------------------------------------
# The code under test
# ---------------------------------------------------------------------------

class ShoppingCart:
    def __init__(self):
        self.items = []

    def add(self, name: str, price: float) -> None:
        self.items.append((name, price))

    def total(self) -> float:
        return sum(price for _, price in self.items)

    def item_count(self) -> int:
        return len(self.items)


# ---------------------------------------------------------------------------
# 1. pytest fixtures
# ---------------------------------------------------------------------------
# A fixture is a function decorated with @pytest.fixture that provides setup
# (and optional teardown) for tests. Any test function that takes a parameter
# with the SAME NAME as a fixture automatically receives its return value.
#
# import pytest
#
# @pytest.fixture
# def empty_cart():
#     return ShoppingCart()
#
# def test_new_cart_is_empty(empty_cart):
#     assert empty_cart.item_count() == 0

def make_empty_cart() -> ShoppingCart:
    """Plain helper standing in for a pytest fixture in this dependency-free file."""
    return ShoppingCart()


# ---------------------------------------------------------------------------
# 2. pytest-style test functions
# ---------------------------------------------------------------------------
# No class or self needed -- pytest discovers any function named `test_*` at
# module level. Assertions are plain `assert expr, "optional message"` --
# pytest rewrites `assert` to show rich diffs on failure (e.g. showing both
# sides of a failed equality), which is one of its biggest advantages over
# unittest's assertEqual().

def test_new_cart_is_empty():
    cart = make_empty_cart()
    assert cart.item_count() == 0
    assert cart.total() == 0


def test_adding_item_increases_total():
    cart = make_empty_cart()
    cart.add("Book", 15.0)
    assert cart.total() == 15.0
    assert cart.item_count() == 1


def test_adding_multiple_items_sums_total():
    cart = make_empty_cart()
    cart.add("Book", 15.0)
    cart.add("Pen", 2.5)
    assert cart.total() == 17.5, "total should be the sum of all item prices"


# ---------------------------------------------------------------------------
# 3. Parametrized tests (pytest-only feature, shown as reference)
# ---------------------------------------------------------------------------
# @pytest.mark.parametrize lets you run the same test logic against many
# inputs without copy-pasting the test function:
#
# import pytest
#
# @pytest.mark.parametrize("price,expected_total", [
#     (10, 10),
#     (0, 0),
#     (99.99, 99.99),
# ])
# def test_single_item_total(price, expected_total):
#     cart = ShoppingCart()
#     cart.add("Item", price)
#     assert cart.total() == expected_total


# ---------------------------------------------------------------------------
# 4. Expecting exceptions with pytest.raises (reference)
# ---------------------------------------------------------------------------
# import pytest
#
# def test_negative_total_not_possible():
#     cart = ShoppingCart()
#     with pytest.raises(ValueError):
#         cart.add("Bad item", -10)  # if ShoppingCart validated this


if __name__ == "__main__":
    # A tiny manual test runner so this file works without pytest installed.
    # In real projects you would just run `pytest` and skip this block entirely.
    tests = [test_new_cart_is_empty, test_adding_item_increases_total, test_adding_multiple_items_sums_total]
    passed, failed = 0, 0
    for test in tests:
        try:
            test()
            print(f"PASS: {test.__name__}")
            passed += 1
        except AssertionError as e:
            print(f"FAIL: {test.__name__} -- {e}")
            failed += 1
    print(f"\n{passed} passed, {failed} failed")
    print("\nFor the real experience, run: pip install pytest && pytest -v " + __file__.split("\\")[-1])
