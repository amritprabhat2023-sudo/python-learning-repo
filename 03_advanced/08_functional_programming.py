"""
Functional programming in Python: first-class functions, map/filter/reduce,
pure functions, and why immutability makes code easier to reason about.
Python isn't a purely functional language, but it borrows these ideas freely.
"""

from functools import reduce


# ---------------------------------------------------------------------------
# 1. Functions are first-class objects
# ---------------------------------------------------------------------------
# You can assign them to variables, pass them as arguments, return them from
# other functions, and store them in data structures -- just like any value.

def square(x: int) -> int:
    return x * x


def cube(x: int) -> int:
    return x ** 3


def demo_first_class_functions() -> None:
    operations = {"square": square, "cube": cube}   # functions stored in a dict
    for name, func in operations.items():
        print(f"{name}(3) = {func(3)}")


# ---------------------------------------------------------------------------
# 2. map, filter, reduce
# ---------------------------------------------------------------------------
# map(func, iterable)     -> applies func to every element
# filter(predicate, iter) -> keeps elements where predicate returns True
# reduce(func, iterable)  -> folds the iterable into a single value

def demo_map_filter_reduce() -> None:
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

    squares = list(map(lambda x: x * x, numbers))
    print(f"squares: {squares}")

    evens = list(filter(lambda x: x % 2 == 0, numbers))
    print(f"evens: {evens}")

    total = reduce(lambda acc, x: acc + x, numbers, 0)
    print(f"sum via reduce: {total}")

    # In practice, a list/generator comprehension is often more readable
    # than map/filter in Python -- shown here for comparison:
    squares_comprehension = [x * x for x in numbers]
    evens_comprehension = [x for x in numbers if x % 2 == 0]
    print(f"squares (comprehension): {squares_comprehension}")
    print(f"evens (comprehension):   {evens_comprehension}")


# ---------------------------------------------------------------------------
# 3. Pure functions
# ---------------------------------------------------------------------------
# A pure function: (1) always returns the same output for the same input,
# and (2) has no side effects (doesn't modify anything outside itself).
# Pure functions are easy to test and reason about in isolation.

def add_pure(a: int, b: int) -> int:
    return a + b  # no side effects, deterministic


total_side_effect = 0

def add_impure(a: int, b: int) -> int:
    global total_side_effect
    total_side_effect += a + b  # mutates state outside the function -- impure
    return a + b


def demo_pure_vs_impure() -> None:
    print(f"add_pure(2, 3) called twice: {add_pure(2, 3)}, {add_pure(2, 3)}  (always identical)")
    add_impure(2, 3)
    add_impure(2, 3)
    print(f"total_side_effect after two impure calls: {total_side_effect}  (external state changed)")


# ---------------------------------------------------------------------------
# 4. Immutability
# ---------------------------------------------------------------------------
# Mutable default arguments and shared mutable state are a classic source of
# bugs. Preferring immutable data (tuples, frozenset, returning new objects
# instead of mutating in place) avoids a whole class of "spooky action at a
# distance" bugs.

def add_item_buggy(item, target_list=[]):  # BUG: default list is created ONCE, shared across calls
    target_list.append(item)
    return target_list


def add_item_fixed(item, target_list=None):
    if target_list is None:
        target_list = []  # a fresh list every call
    target_list.append(item)
    return target_list


def demo_mutable_default_pitfall() -> None:
    print(f"buggy call 1: {add_item_buggy('a')}")
    print(f"buggy call 2: {add_item_buggy('b')}  <- unexpectedly contains 'a' too!")

    print(f"fixed call 1: {add_item_fixed('a')}")
    print(f"fixed call 2: {add_item_fixed('b')}  <- correctly independent")


# ---------------------------------------------------------------------------
# 5. Function composition
# ---------------------------------------------------------------------------

def compose(*functions):
    """Combine functions right-to-left: compose(f, g)(x) == f(g(x))."""
    def composed(x):
        result = x
        for func in reversed(functions):
            result = func(result)
        return result
    return composed


def demo_composition() -> None:
    add_one = lambda x: x + 1
    double = lambda x: x * 2

    pipeline = compose(double, add_one)  # double(add_one(x))
    print(f"compose(double, add_one)(5) = {pipeline(5)}")  # (5+1)*2 = 12


if __name__ == "__main__":
    demo_first_class_functions()
    print()
    demo_map_filter_reduce()
    print()
    demo_pure_vs_impure()
    print()
    demo_mutable_default_pitfall()
    print()
    demo_composition()
