"""
Memory management in Python: reference counting, the garbage collector (gc
module), and how circular references can cause memory leaks.
"""

import gc
import sys
import weakref


# ---------------------------------------------------------------------------
# 1. Reference counting -- Python's primary memory management strategy
# ---------------------------------------------------------------------------
# Every object keeps a count of how many references point to it. When the
# count hits zero, CPython frees the object's memory IMMEDIATELY (no waiting
# for a garbage collection cycle).

def demo_refcount() -> None:
    a = [1, 2, 3]
    # sys.getrefcount() itself creates a temporary reference (its own
    # argument), so the count is always 1 higher than you might expect.
    print(f"refcount of a right after creation: {sys.getrefcount(a) - 1}")

    b = a  # a second reference to the SAME list
    print(f"refcount after `b = a`:             {sys.getrefcount(a) - 1}")

    del b  # remove one reference
    print(f"refcount after `del b`:             {sys.getrefcount(a) - 1}")


# ---------------------------------------------------------------------------
# 2. Circular references -- where refcounting alone fails
# ---------------------------------------------------------------------------
# If two objects reference each other, their refcounts never reach zero even
# after nothing else in the program can reach them. This is where the
# garbage collector (a separate, periodic process) comes in: it specifically
# looks for groups of objects that reference each other but are unreachable
# from anywhere else, and frees them.

class Node:
    def __init__(self, name: str):
        self.name = name
        self.partner: "Node | None" = None

    def __del__(self):
        # __del__ runs when an object is actually destroyed -- printing here
        # lets us observe WHEN cleanup really happens.
        print(f"  Node '{self.name}' destroyed")


def demo_circular_reference() -> None:
    gc.disable()  # disable automatic collection so we can see the effect clearly

    print("Creating two nodes that reference each other...")
    a = Node("A")
    b = Node("B")
    a.partner = b
    b.partner = a  # circular reference: a -> b -> a

    print("Deleting local variables a and b...")
    del a
    del b
    print("(nothing destroyed yet -- refcounts never hit 0 because of the cycle)")

    print("Running gc.collect() to force a garbage collection cycle...")
    collected = gc.collect()
    print(f"gc.collect() freed {collected} unreachable objects")

    gc.enable()  # restore normal automatic collection


# ---------------------------------------------------------------------------
# 3. Avoiding cycles with weak references
# ---------------------------------------------------------------------------
# A `weakref` lets one object refer to another WITHOUT increasing its
# reference count -- so it can't create a cycle. Common for caches and
# parent/child relationships (child holds a weak ref back to its parent).

class Parent:
    def __init__(self, name: str):
        self.name = name
        self.children = []

    def __del__(self):
        print(f"  Parent '{self.name}' destroyed")


class Child:
    def __init__(self, name: str, parent: Parent):
        self.name = name
        self.parent = weakref.ref(parent)  # weak reference, not a normal one
        parent.children.append(self)

    def __del__(self):
        print(f"  Child '{self.name}' destroyed")


def demo_weakref() -> None:
    parent = Parent("Alice")
    child = Child("Bob", parent)

    print(f"child.parent() -> {child.parent().name}")  # call it like a function to get the object

    print("Deleting the parent...")
    del parent
    # Because Child only holds a WEAK reference, the Parent's refcount can
    # drop to zero and it gets destroyed immediately -- no gc.collect() needed.
    print(f"child.parent() after deleting parent -> {child.parent()}")  # None


if __name__ == "__main__":
    print("=== Reference counting ===")
    demo_refcount()

    print("\n=== Circular reference (needs the gc module) ===")
    demo_circular_reference()

    print("\n=== Weak references (avoid the cycle entirely) ===")
    demo_weakref()
