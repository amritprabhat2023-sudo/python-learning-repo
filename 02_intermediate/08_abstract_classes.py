"""
Abstract Base Classes (ABC): a way to define a "contract" that subclasses
MUST implement, enforced by Python itself (unlike NotImplementedError,
which only fails at call-time, not at instantiation-time).
"""

from abc import ABC, abstractmethod


class PaymentMethod(ABC):
    @abstractmethod
    def pay(self, amount):
        """Every subclass MUST implement this."""
        raise NotImplementedError

    @abstractmethod
    def refund(self, amount):
        raise NotImplementedError

    def receipt(self, amount):
        # Regular (non-abstract) methods CAN have a shared default implementation
        # that subclasses inherit for free.
        return f"Receipt: {type(self).__name__} processed {amount}"


class CreditCardPayment(PaymentMethod):
    def pay(self, amount):
        return f"Charged {amount} to credit card."

    def refund(self, amount):
        return f"Refunded {amount} to credit card."


class UpiPayment(PaymentMethod):
    def pay(self, amount):
        return f"Paid {amount} via UPI."

    def refund(self, amount):
        return f"Refunded {amount} via UPI."


class BrokenPayment(PaymentMethod):
    def pay(self, amount):
        return "paying..."
    # Forgot to implement refund() on purpose, to demonstrate the enforcement.


if __name__ == "__main__":
    cc = CreditCardPayment()
    upi = UpiPayment()

    print(cc.pay(500))
    print(cc.receipt(500))  # inherited shared method
    print(upi.refund(200))

    print("\nWhy use ABC instead of just raising NotImplementedError?")
    print("Because Python refuses to even CREATE an incomplete subclass:")
    try:
        broken = BrokenPayment()  # fails immediately, before any method is even called
    except TypeError as e:
        print(f"Blocked at instantiation as expected: {e}")

    print("\nYou also can't instantiate the abstract class itself:")
    try:
        PaymentMethod()
    except TypeError as e:
        print(f"Blocked as expected: {e}")
