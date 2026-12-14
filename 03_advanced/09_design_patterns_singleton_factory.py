"""
Design patterns, part 1: Singleton and Factory.
These are reusable solutions to common design problems -- knowing the names
helps you communicate design decisions with other engineers.
"""

from typing import Optional


# ---------------------------------------------------------------------------
# 1. Singleton -- ensure a class has only ONE instance
# ---------------------------------------------------------------------------
# Use case: a single shared config object, a connection pool, a logger.
# Caution: singletons introduce global state, which can make testing harder --
# use them sparingly.

class AppConfig:
    _instance: Optional["AppConfig"] = None

    def __new__(cls):
        # __new__ controls OBJECT CREATION (before __init__ runs).
        # We intercept it to return the same instance every time.
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.settings = {"debug": False, "env": "production"}
        return cls._instance


def demo_singleton() -> None:
    config1 = AppConfig()
    config2 = AppConfig()

    config1.settings["debug"] = True

    print(f"config1 is config2: {config1 is config2}")   # True -- same object
    print(f"config2.settings:   {config2.settings}")      # sees config1's change too


# ---------------------------------------------------------------------------
# 2. A more Pythonic singleton: module-level instance
# ---------------------------------------------------------------------------
# In Python, a module is already only imported once and cached in
# `sys.modules`, so a plain module-level object often IS your singleton --
# no special class needed. This is idiomatic and simpler than __new__ tricks.

class _Logger:
    def __init__(self):
        self.logs = []

    def log(self, message: str) -> None:
        self.logs.append(message)
        print(f"LOG: {message}")


logger = _Logger()  # every `from this_module import logger` gets the same object


def demo_module_level_singleton() -> None:
    logger.log("app started")
    logger.log("app processing")
    print(f"All logs so far: {logger.logs}")


# ---------------------------------------------------------------------------
# 3. Factory -- centralize object creation logic
# ---------------------------------------------------------------------------
# Use case: you have several related classes and want calling code to ask
# for "a notifier of this type" without knowing the concrete class names or
# construction details.

class EmailNotifier:
    def send(self, message: str) -> None:
        print(f"[Email] Sending: {message}")


class SMSNotifier:
    def send(self, message: str) -> None:
        print(f"[SMS] Sending: {message}")


class PushNotifier:
    def send(self, message: str) -> None:
        print(f"[Push] Sending: {message}")


class NotifierFactory:
    _notifiers = {
        "email": EmailNotifier,
        "sms": SMSNotifier,
        "push": PushNotifier,
    }

    @staticmethod
    def create(notifier_type: str):
        notifier_cls = NotifierFactory._notifiers.get(notifier_type)
        if notifier_cls is None:
            raise ValueError(f"Unknown notifier type: {notifier_type}")
        return notifier_cls()


def demo_factory() -> None:
    for kind in ["email", "sms", "push"]:
        notifier = NotifierFactory.create(kind)
        notifier.send("Your order has shipped!")

    try:
        NotifierFactory.create("carrier-pigeon")
    except ValueError as e:
        print(f"Caught expected error: {e}")

    # The caller never needed to know EmailNotifier/SMSNotifier/PushNotifier
    # exist -- adding a new notifier type only means editing the factory,
    # not every place that creates notifiers.


if __name__ == "__main__":
    demo_singleton()
    print()
    demo_module_level_singleton()
    print()
    demo_factory()
