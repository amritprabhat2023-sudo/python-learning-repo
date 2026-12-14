"""
The `enum` module: naming a fixed set of related constants, instead of using
plain strings or integers scattered through your code.
"""

from enum import Enum, IntEnum, auto


# ---------------------------------------------------------------------------
# 1. The problem with plain constants
# ---------------------------------------------------------------------------
# Without Enum, people often write:
#
#   STATUS_PENDING = "pending"
#   STATUS_SHIPPED = "shipped"
#   STATUS_DELIVERED = "delivered"
#
# This works, but there's nothing grouping these together, nothing stopping
# a typo like "shiped" from silently creating a NEW, wrong value, and no
# easy way to list "all valid statuses".


# ---------------------------------------------------------------------------
# 2. A basic Enum
# ---------------------------------------------------------------------------

class OrderStatus(Enum):
    PENDING = "pending"
    SHIPPED = "shipped"
    DELIVERED = "delivered"
    CANCELLED = "cancelled"


def demo_basic_enum() -> None:
    status = OrderStatus.SHIPPED

    print(f"status:       {status}")          # OrderStatus.SHIPPED
    print(f"status.name:  {status.name}")     # SHIPPED
    print(f"status.value: {status.value}")    # shipped

    # Comparisons use identity/equality on the enum member, not the raw string:
    if status == OrderStatus.SHIPPED:
        print("Order has shipped!")

    # A typo here raises immediately instead of silently creating a new status:
    try:
        OrderStatus("shiped")
    except ValueError as e:
        print(f"Caught expected error: {e}")

    # Enums are iterable -- easy to list every valid value:
    print(f"All statuses: {[s.value for s in OrderStatus]}")


# ---------------------------------------------------------------------------
# 3. auto() -- let Python assign values for you
# ---------------------------------------------------------------------------
# Use auto() when the actual underlying value doesn't matter, only that each
# member is distinct.

class Direction(Enum):
    NORTH = auto()
    SOUTH = auto()
    EAST = auto()
    WEST = auto()


def demo_auto() -> None:
    print(f"Direction.NORTH = {Direction.NORTH}, value = {Direction.NORTH.value}")
    for d in Direction:
        print(f"  {d.name} -> {d.value}")


# ---------------------------------------------------------------------------
# 4. IntEnum -- when you need the members to also behave like plain ints
# ---------------------------------------------------------------------------
# Regular Enum members are NOT equal to raw ints (OrderStatus.PENDING != 1).
# IntEnum members ARE also real ints, useful for things like HTTP status
# codes or priority levels where you sometimes need arithmetic/comparison
# against plain numbers.

class Priority(IntEnum):
    LOW = 1
    MEDIUM = 2
    HIGH = 3
    CRITICAL = 4


def demo_int_enum() -> None:
    task_priority = Priority.HIGH

    print(f"task_priority == 3: {task_priority == 3}")           # True, unlike plain Enum
    print(f"task_priority > Priority.LOW: {task_priority > Priority.LOW}")  # comparisons work
    print(f"sorted priorities: {sorted([Priority.HIGH, Priority.LOW, Priority.CRITICAL])}")


# ---------------------------------------------------------------------------
# 5. Using an enum to drive behavior cleanly (instead of if/elif chains)
# ---------------------------------------------------------------------------

def next_status(status: OrderStatus) -> OrderStatus:
    transitions = {
        OrderStatus.PENDING: OrderStatus.SHIPPED,
        OrderStatus.SHIPPED: OrderStatus.DELIVERED,
    }
    return transitions.get(status, status)  # no valid transition -> stay the same


def demo_enum_driven_logic() -> None:
    status = OrderStatus.PENDING
    for _ in range(3):
        print(f"status: {status.value}")
        status = next_status(status)


if __name__ == "__main__":
    demo_basic_enum()
    print()
    demo_auto()
    print()
    demo_int_enum()
    print()
    demo_enum_driven_logic()
