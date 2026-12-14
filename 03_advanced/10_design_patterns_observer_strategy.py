"""
Design patterns, part 2: Observer and Strategy.
"""

from typing import Callable, List


# ---------------------------------------------------------------------------
# 1. Observer -- notify subscribers when something happens
# ---------------------------------------------------------------------------
# Use case: event systems, UI widgets reacting to state changes, pub/sub.
# The "subject" doesn't need to know WHAT its observers do, only that they
# have a method to call when something changes.

class Subject:
    def __init__(self):
        self._observers: List[Callable[[str], None]] = []

    def subscribe(self, observer: Callable[[str], None]) -> None:
        self._observers.append(observer)

    def unsubscribe(self, observer: Callable[[str], None]) -> None:
        self._observers.remove(observer)

    def notify(self, event: str) -> None:
        for observer in self._observers:
            observer(event)


class EmailAlerts:
    def __call__(self, event: str) -> None:
        print(f"[Email] New event: {event}")


def sms_alert(event: str) -> None:
    print(f"[SMS] New event: {event}")


def demo_observer() -> None:
    order_system = Subject()

    email_observer = EmailAlerts()
    order_system.subscribe(email_observer)
    order_system.subscribe(sms_alert)

    order_system.notify("Order #123 shipped")

    order_system.unsubscribe(sms_alert)
    print("-- unsubscribed sms_alert --")
    order_system.notify("Order #123 delivered")


# ---------------------------------------------------------------------------
# 2. Strategy -- swap an algorithm at runtime
# ---------------------------------------------------------------------------
# Use case: multiple ways to do the same kind of task (sorting, pricing,
# payment processing) where you want to choose the algorithm dynamically
# without a pile of if/elif branches scattered through your code.

class DiscountStrategy:
    def apply(self, price: float) -> float:
        raise NotImplementedError


class NoDiscount(DiscountStrategy):
    def apply(self, price: float) -> float:
        return price


class PercentageDiscount(DiscountStrategy):
    def __init__(self, percent: float):
        self.percent = percent

    def apply(self, price: float) -> float:
        return price * (1 - self.percent / 100)


class FlatDiscount(DiscountStrategy):
    def __init__(self, amount: float):
        self.amount = amount

    def apply(self, price: float) -> float:
        return max(0.0, price - self.amount)


class ShoppingCart:
    def __init__(self, strategy: DiscountStrategy):
        self.strategy = strategy
        self.items: List[float] = []

    def add_item(self, price: float) -> None:
        self.items.append(price)

    def total(self) -> float:
        subtotal = sum(self.items)
        return self.strategy.apply(subtotal)


def demo_strategy() -> None:
    cart = ShoppingCart(strategy=NoDiscount())
    cart.add_item(100)
    cart.add_item(50)
    print(f"No discount:        {cart.total()}")

    cart.strategy = PercentageDiscount(10)  # swap the algorithm at runtime
    print(f"10% discount:       {cart.total()}")

    cart.strategy = FlatDiscount(20)
    print(f"Flat $20 discount:  {cart.total()}")


# ---------------------------------------------------------------------------
# 3. Strategy the "Pythonic" way -- plain functions instead of classes
# ---------------------------------------------------------------------------
# Since functions are first-class in Python (see 08_functional_programming.py),
# you often don't need a full class hierarchy for Strategy -- a function
# reference is enough.

def demo_strategy_with_functions() -> None:
    strategies = {
        "none": lambda price: price,
        "10_percent": lambda price: price * 0.9,
        "flat_20": lambda price: max(0.0, price - 20),
    }

    subtotal = 150
    for name, strategy_fn in strategies.items():
        print(f"{name}: {strategy_fn(subtotal)}")


if __name__ == "__main__":
    demo_observer()
    print()
    demo_strategy()
    print()
    demo_strategy_with_functions()
