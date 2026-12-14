"""
Descriptors: objects that customize attribute access (get/set/delete) on
OTHER classes, by implementing __get__, __set__, and/or __delete__.
`property` (which you may already know) is actually built on descriptors.
"""


# ---------------------------------------------------------------------------
# 1. The descriptor protocol
# ---------------------------------------------------------------------------
# If a class defines __get__ (and optionally __set__/__delete__) and an
# INSTANCE of that class is used as a class attribute on another class,
# Python routes attribute access through those methods.

class LoggedAttribute:
    """A descriptor that logs every read and write of the attribute it manages."""

    def __set_name__(self, owner, name):
        # Called automatically by Python with the name the descriptor was
        # assigned to, e.g. `age = LoggedAttribute()` -> name = "age".
        self.name = f"_{name}"

    def __get__(self, instance, owner):
        if instance is None:
            return self  # accessed on the class itself, not an instance
        value = getattr(instance, self.name, None)
        print(f"  [GET] {self.name} -> {value}")
        return value

    def __set__(self, instance, value):
        print(f"  [SET] {self.name} = {value}")
        setattr(instance, self.name, value)


class Person:
    age = LoggedAttribute()

    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age  # triggers LoggedAttribute.__set__


def demo_basic_descriptor() -> None:
    p = Person("Alice", 30)
    print(f"p.age = {p.age}")  # triggers LoggedAttribute.__get__


# ---------------------------------------------------------------------------
# 2. A practical use case: validation on assignment
# ---------------------------------------------------------------------------
# This is the real reason to reach for a descriptor: reusable validation
# logic you don't want to copy-paste into every property setter.

class PositiveNumber:
    def __set_name__(self, owner, name):
        self.name = f"_{name}"

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return getattr(instance, self.name)

    def __set__(self, instance, value):
        if not isinstance(value, (int, float)) or value <= 0:
            raise ValueError(f"{self.name.lstrip('_')} must be a positive number, got {value!r}")
        setattr(instance, self.name, value)


class Product:
    price = PositiveNumber()
    quantity = PositiveNumber()

    def __init__(self, name: str, price: float, quantity: int):
        self.name = name
        self.price = price
        self.quantity = quantity

    def total(self) -> float:
        return self.price * self.quantity


def demo_validation_descriptor() -> None:
    p = Product("Widget", 9.99, 3)
    print(f"Total for {p.name}: {p.total()}")

    try:
        p.price = -5  # rejected by PositiveNumber.__set__
    except ValueError as e:
        print(f"Caught expected error: {e}")

    # The SAME descriptor class is reused for both `price` and `quantity`
    # -- that reuse is the whole point, versus writing two near-identical
    # @property setters by hand.


# ---------------------------------------------------------------------------
# 3. property() is a descriptor under the hood
# ---------------------------------------------------------------------------

class Circle:
    def __init__(self, radius: float):
        self._radius = radius

    @property
    def radius(self) -> float:
        return self._radius

    @radius.setter
    def radius(self, value: float) -> None:
        if value <= 0:
            raise ValueError("radius must be positive")
        self._radius = value

    @property
    def area(self) -> float:
        return 3.14159 * self._radius ** 2


def demo_property_is_a_descriptor() -> None:
    c = Circle(2)
    print(f"area = {c.area}")
    print(f"type(Circle.radius) = {type(Circle.radius)}")  # <class 'property'>
    # `property` itself implements __get__/__set__ -- it IS a descriptor,
    # just one built into Python so you rarely need to write your own.


if __name__ == "__main__":
    demo_basic_descriptor()
    print()
    demo_validation_descriptor()
    print()
    demo_property_is_a_descriptor()
