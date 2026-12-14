"""
Metaclasses: a class is itself an object, and its "type" is a metaclass.
Metaclasses let you customize how classes (not instances) are created.
This is an advanced, rarely-needed feature — most frameworks (Django ORM,
dataclasses' cousins) use it internally, but you'll seldom write one yourself.
"""


# ---------------------------------------------------------------------------
# 1. Classes are objects too
# ---------------------------------------------------------------------------

class Dog:
    pass


def demo_class_is_an_object() -> None:
    d = Dog()
    print(f"type(d)   = {type(d)}")     # <class '__main__.Dog'>  -> Dog is d's class
    print(f"type(Dog) = {type(Dog)}")   # <class 'type'>          -> type is Dog's metaclass
    # Every class in Python, unless told otherwise, is an instance of `type`.


# ---------------------------------------------------------------------------
# 2. Creating a class dynamically with type()
# ---------------------------------------------------------------------------
# `type(name, bases, namespace)` is literally how the `class` statement
# builds a class under the hood.

def greet(self) -> str:
    return f"Hi, I'm {self.name}"


def demo_type_as_class_factory() -> None:
    # Equivalent to: class Person: name = "Anon"; def greet(self): ...
    Person = type("Person", (object,), {"name": "Anon", "greet": greet})
    p = Person()
    print(p.greet())
    print(f"Person was built by type(), and is itself of type: {type(Person)}")


# ---------------------------------------------------------------------------
# 3. A custom metaclass
# ---------------------------------------------------------------------------
# A metaclass inherits from `type` and can override `__new__`/`__init__` to
# hook into class CREATION (this runs once, when the class itself is defined,
# not each time you make an instance).

class UpperAttrMeta(type):
    """A metaclass that uppercases all non-dunder attribute names."""

    def __new__(mcs, name, bases, namespace):
        uppercase_namespace = {
            (key.upper() if not key.startswith("__") else key): value
            for key, value in namespace.items()
        }
        return super().__new__(mcs, name, bases, uppercase_namespace)


class Config(metaclass=UpperAttrMeta):
    debug = True
    version = "1.0"


def demo_custom_metaclass() -> None:
    # Because of the metaclass, `debug` became `DEBUG` at class-creation time.
    print(f"Config.DEBUG   = {Config.DEBUG}")
    print(f"Config.VERSION = {Config.VERSION}")
    print(f"hasattr(Config, 'debug') = {hasattr(Config, 'debug')}")  # False


# ---------------------------------------------------------------------------
# 4. A realistic use case: enforcing a rule across all subclasses
# ---------------------------------------------------------------------------
# This is closer to why real frameworks use metaclasses: to validate or
# register every subclass automatically, without each subclass author
# having to remember to do it.

class RequireNameMeta(type):
    def __new__(mcs, name, bases, namespace):
        cls = super().__new__(mcs, name, bases, namespace)
        # Skip the check for the base class itself
        if bases and "name" not in namespace:
            raise TypeError(f"Class '{name}' must define a 'name' class attribute")
        return cls


class Plugin(metaclass=RequireNameMeta):
    name = "base-plugin"


def demo_enforced_rule() -> None:
    class GoodPlugin(Plugin):
        name = "good-plugin"
    print(f"GoodPlugin.name = {GoodPlugin.name}")

    try:
        class BadPlugin(Plugin):
            pass  # forgot to set `name` -> metaclass raises at class-definition time
    except TypeError as e:
        print(f"Caught expected error: {e}")


if __name__ == "__main__":
    demo_class_is_an_object()
    print()
    demo_type_as_class_factory()
    print()
    demo_custom_metaclass()
    print()
    demo_enforced_rule()
    print("\nIn practice: prefer __init_subclass__ (simpler) unless you truly")
    print("need to control class creation itself — metaclasses are a last resort.")
