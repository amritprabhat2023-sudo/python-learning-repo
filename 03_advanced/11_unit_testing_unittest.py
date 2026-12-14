"""
Unit testing with the built-in `unittest` module: TestCase, assertions,
setUp/tearDown, and how to run tests.

Run this file directly to execute the tests (it calls unittest.main() at the
bottom) -- no extra installs needed, unittest ships with Python.
"""

import unittest


# ---------------------------------------------------------------------------
# The code under test
# ---------------------------------------------------------------------------

class BankAccount:
    def __init__(self, balance: float = 0):
        self.balance = balance

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("deposit amount must be positive")
        self.balance += amount

    def withdraw(self, amount: float) -> None:
        if amount > self.balance:
            raise ValueError("insufficient funds")
        self.balance -= amount


# ---------------------------------------------------------------------------
# 1. A basic TestCase
# ---------------------------------------------------------------------------
# - Test classes inherit from unittest.TestCase.
# - Test methods MUST start with `test_` -- that's how unittest discovers them.
# - Each test method should check ONE behavior, so a failure tells you
#   exactly what broke.

class TestBankAccountDeposit(unittest.TestCase):

    def setUp(self):
        # setUp runs before EVERY test method in this class -- use it for
        # fresh state so tests don't affect each other.
        self.account = BankAccount(balance=100)

    def test_deposit_increases_balance(self):
        self.account.deposit(50)
        self.assertEqual(self.account.balance, 150)

    def test_deposit_zero_raises_error(self):
        # assertRaises checks that the given exception type is raised.
        with self.assertRaises(ValueError):
            self.account.deposit(0)

    def test_deposit_negative_raises_error(self):
        with self.assertRaises(ValueError):
            self.account.deposit(-10)

    def tearDown(self):
        # tearDown runs after EVERY test -- useful for cleanup (closing
        # files, connections, etc.). Not needed here, shown for completeness.
        pass


class TestBankAccountWithdraw(unittest.TestCase):

    def setUp(self):
        self.account = BankAccount(balance=100)

    def test_withdraw_decreases_balance(self):
        self.account.withdraw(40)
        self.assertEqual(self.account.balance, 60)

    def test_withdraw_more_than_balance_raises_error(self):
        with self.assertRaises(ValueError):
            self.account.withdraw(200)

    def test_withdraw_exact_balance_is_allowed(self):
        self.account.withdraw(100)
        self.assertEqual(self.account.balance, 0)


# ---------------------------------------------------------------------------
# 2. Common assertion methods (reference)
# ---------------------------------------------------------------------------
# assertEqual(a, b)        a == b
# assertNotEqual(a, b)     a != b
# assertTrue(x)            bool(x) is True
# assertFalse(x)           bool(x) is False
# assertIsNone(x)          x is None
# assertIn(a, b)           a in b
# assertRaises(Error)      code inside the `with` block raises Error
# assertAlmostEqual(a, b)  useful for floating point comparisons

class TestAssertionExamples(unittest.TestCase):
    def test_assertion_reference(self):
        self.assertEqual(2 + 2, 4)
        self.assertTrue(5 > 3)
        self.assertFalse(5 < 3)
        self.assertIsNone(None)
        self.assertIn(3, [1, 2, 3])
        self.assertAlmostEqual(0.1 + 0.2, 0.3, places=7)  # floats need tolerance


if __name__ == "__main__":
    # unittest.main() discovers every TestCase in this file and runs it.
    # `-v` (verbose) prints each test name and PASS/FAIL individually.
    unittest.main(verbosity=2)
