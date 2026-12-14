"""
The `@dataclass` decorator: a shortcut for classes that mainly exist to
hold data, auto-generating __init__, __repr__, __eq__ and more.
"""

from dataclasses import dataclass, field, asdict
from typing import List


# ---------------------------------------------------------------------------
# 1. The problem dataclasses solve
# ---------------------------------------------------------------------------
# A plain class needs boilerplate for even simple data containers:

class PointOldStyle:
    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"PointOldStyle(x={self.x}, y={self.y})"

    def __eq__(self, other):
        if not isinstance(other, PointOldStyle):
            return NotImplemented
        return self.x == other.x and self.y == other.y


# ---------------------------------------------------------------------------
# 2. The same thing with @dataclass
# ---------------------------------------------------------------------------
# __init__, __repr__, and __eq__ are generated automatically from the
# type-annotated class attributes.

@dataclass
class Point:
    x: float
    y: float


def demo_basic_dataclass() -> None:
    p1 = Point(1.0, 2.0)
    p2 = Point(1.0, 2.0)
    p3 = Point(3.0, 4.0)

    print(p1)                  # uses the generated __repr__
    print(f"p1 == p2: {p1 == p2}")  # True -- generated __eq__ compares field values
    print(f"p1 == p3: {p1 == p3}")  # False


# ---------------------------------------------------------------------------
# 3. Default values and default_factory
# ---------------------------------------------------------------------------
# Mutable defaults (lists, dicts) can't be written directly as `= []` --
# that has the same shared-default-argument bug seen in
# 08_functional_programming.py. `field(default_factory=...)` fixes this by
# calling a fresh factory function for every new instance.

@dataclass
class Student:
    name: str
    grade: int = 9                       # simple default
    subjects: List[str] = field(default_factory=list)  # safe mutable default


def demo_defaults() -> None:
    s1 = Student("Alice")
    s1.subjects.append("Math")

    s2 = Student("Bob")  # gets its OWN empty list, not s1's

    print(f"s1: {s1}")
    print(f"s2: {s2}  <- correctly empty, not shared with s1")


# ---------------------------------------------------------------------------
# 4. Frozen dataclasses -- immutable instances
# ---------------------------------------------------------------------------
# `frozen=True` makes instances read-only after creation (raises on
# attribute assignment) and also makes them hashable, so they can be used
# as dict keys or set members.

@dataclass(frozen=True)
class Coordinates:
    latitude: float
    longitude: float


def demo_frozen_dataclass() -> None:
    coord = Coordinates(28.6139, 77.2090)
    print(f"coord: {coord}")

    try:
        coord.latitude = 0.0  # not allowed on a frozen dataclass
    except Exception as e:
        print(f"Caught expected error: {type(e).__name__}: {e}")

    # Because it's frozen (and hashable), it can go into a set:
    unique_locations = {coord, Coordinates(28.6139, 77.2090), Coordinates(1.0, 1.0)}
    print(f"unique locations count (duplicate collapsed): {len(unique_locations)}")


# ---------------------------------------------------------------------------
# 5. Converting a dataclass to a dict
# ---------------------------------------------------------------------------

@dataclass
class Order:
    order_id: int
    items: List[str]
    total: float


def demo_asdict() -> None:
    order = Order(order_id=1001, items=["Book", "Pen"], total=17.5)
    print(f"as dict: {asdict(order)}")  # handy for JSON serialization, logging, etc.


if __name__ == "__main__":
    demo_basic_dataclass()
    print()
    demo_defaults()
    print()
    demo_frozen_dataclass()
    print()
    demo_asdict()
