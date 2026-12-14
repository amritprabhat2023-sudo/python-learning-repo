"""
Type hints and the `typing` module: Python stays dynamically typed at
runtime, but type hints let tools like mypy/pyright (and your editor) catch
mistakes before you run the code.
"""

from typing import List, Dict, Optional, Union, Tuple, Callable, Any


# ---------------------------------------------------------------------------
# 1. Basic type hints
# ---------------------------------------------------------------------------
# Hints are just annotations — Python does NOT enforce them at runtime.
# They exist for readability and for external type-checkers.

def greet(name: str, age: int) -> str:
    return f"{name} is {age} years old"


def demo_basic_hints() -> None:
    print(greet("Alice", 30))
    # Python won't stop you from doing this, but a type checker (mypy) would flag it:
    print(greet("Bob", "not a number"))  # runs fine at runtime, but is a type error


# ---------------------------------------------------------------------------
# 2. Collection types
# ---------------------------------------------------------------------------
# Since Python 3.9 you can use built-in generics directly (list[int], dict[str, int]).
# The `typing` module versions (List, Dict, ...) still work and are common in
# older codebases — both are shown here since you'll see both in the wild.

def average(numbers: List[float]) -> float:
    return sum(numbers) / len(numbers)


def word_lengths(words: List[str]) -> Dict[str, int]:
    return {word: len(word) for word in words}


# Modern (3.9+) equivalent syntax, shown for comparison:
def average_modern(numbers: list[float]) -> float:
    return sum(numbers) / len(numbers)


def demo_collections() -> None:
    print(average([1.0, 2.0, 3.0]))
    print(word_lengths(["hi", "hello", "hey"]))


# ---------------------------------------------------------------------------
# 3. Optional and Union
# ---------------------------------------------------------------------------
# Optional[X] means "X or None" — it's shorthand for Union[X, None].
# Union[X, Y] means "either X or Y".

def find_user(user_id: int) -> Optional[str]:
    users = {1: "Alice", 2: "Bob"}
    return users.get(user_id)  # returns None if not found


def parse_id(raw: Union[str, int]) -> int:
    return int(raw)  # works whether raw is already an int or a numeric string


def demo_optional_union() -> None:
    print(find_user(1))
    print(find_user(99))
    print(parse_id("42"))
    print(parse_id(42))


# ---------------------------------------------------------------------------
# 4. Tuples with fixed shapes, and Callable for function types
# ---------------------------------------------------------------------------

def min_max(numbers: List[int]) -> Tuple[int, int]:
    return min(numbers), max(numbers)


# Callable[[arg_types], return_type] describes a function's signature.
def apply_twice(func: Callable[[int], int], value: int) -> int:
    return func(func(value))


def demo_tuple_callable() -> None:
    print(min_max([3, 1, 4, 1, 5, 9]))
    print(apply_twice(lambda x: x * 2, 3))  # (3*2)*2 = 12


# ---------------------------------------------------------------------------
# 5. `Any` — the escape hatch (use sparingly)
# ---------------------------------------------------------------------------
# `Any` tells the type checker "don't check this, trust me". Useful for
# gradually adding types to old code, but it defeats the purpose if overused.

def process_anything(value: Any) -> Any:
    return value


# ---------------------------------------------------------------------------
# 6. Type-checking at runtime with `typing` vs enforcing types
# ---------------------------------------------------------------------------
# Type hints are NOT validated automatically at runtime. If you need runtime
# validation (e.g. for API input), use a library like `pydantic`, or check
# manually with isinstance().

def safe_divide(a: object, b: object) -> float:
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("a and b must be numbers")
    return a / b


def demo_runtime_check() -> None:
    print(safe_divide(10, 2))
    try:
        safe_divide(10, "two")
    except TypeError as e:
        print(f"Caught expected error: {e}")


if __name__ == "__main__":
    demo_basic_hints()
    demo_collections()
    demo_optional_union()
    demo_tuple_callable()
    demo_runtime_check()
    print("\nTip: run `pip install mypy` then `mypy 05_type_hints_and_typing.py`")
    print("to see it flag the intentional type error in demo_basic_hints().")
