"""
Common Python gotchas that interviewers love to probe.

Getting these wrong (or not being able to explain WHY they happen) is a
classic way to lose points even when your algorithm is correct. Each
section below demonstrates the gotcha, then the fix.
"""

import copy


def mutable_default_argument_gotcha():
    """A mutable default argument (list/dict/set) is created ONCE, when the
    function is defined — not fresh on every call. All calls that rely on
    the default share the SAME object, causing surprising accumulation.
    """
    def broken_append(item, target=[]):  # BUG: shared default list
        target.append(item)
        return target

    first_call = broken_append(1)
    second_call = broken_append(2)  # you'd expect [2], you get [1, 2]

    def fixed_append(item, target=None):  # FIX: use None, create fresh list inside
        if target is None:
            target = []
        target.append(item)
        return target

    fixed_first = fixed_append(1)
    fixed_second = fixed_append(2)

    return first_call, second_call, fixed_first, fixed_second


def shallow_vs_deep_copy():
    """copy.copy() (or list(x), x[:], dict(x)) only copies one level deep —
    nested mutable objects are still SHARED between original and copy.
    copy.deepcopy() recursively copies everything, so nested objects are
    fully independent.
    """
    original = {"name": "Alice", "scores": [90, 85]}

    shallow = copy.copy(original)
    shallow["scores"].append(100)  # mutates the list shared with `original` too

    original2 = {"name": "Bob", "scores": [90, 85]}
    deep = copy.deepcopy(original2)
    deep["scores"].append(100)  # does NOT affect original2's list

    return original, shallow, original2, deep


def is_vs_equals():
    """`==` compares VALUE equality (calls __eq__).
    `is` compares IDENTITY — whether two names point to the exact same
    object in memory. Mixing these up is a very common bug source,
    especially with None (always use `is None`, never `== None`).
    """
    a = [1, 2, 3]
    b = [1, 2, 3]
    c = a

    value_equal = (a == b)      # True: same contents
    identity_equal = (a is b)   # False: different list objects
    same_object = (a is c)      # True: c is literally the same object as a

    return value_equal, identity_equal, same_object


def integer_caching_gotcha():
    """CPython pre-caches and reuses small integers (-5 to 256) as singletons
    for performance. So `is` happens to return True for small ints, but this
    is an implementation detail you should NEVER rely on — always use `==`
    to compare values.
    """
    small_a = 100
    small_b = 100
    small_is_same = (small_a is small_b)  # True in CPython, but don't rely on it

    large_a = 1000
    large_b = 1000
    large_is_same = (large_a is large_b)  # Usually False — different objects

    return small_is_same, large_is_same


def list_slicing_edge_cases():
    """Slicing never raises IndexError, even with out-of-range indices —
    it just clamps to the available range. This surprises people coming
    from languages where out-of-bounds access crashes.
    """
    nums = [0, 1, 2, 3, 4]

    beyond_end = nums[2:100]     # clamps to [2, 3, 4], no error
    negative_index = nums[-2:]   # last two elements: [3, 4]
    reversed_copy = nums[::-1]   # whole list reversed: [4, 3, 2, 1, 0]
    every_other = nums[::2]      # [0, 2, 4]
    empty_slice = nums[10:20]    # completely out of range -> [] not an error

    return beyond_end, negative_index, reversed_copy, every_other, empty_slice


def late_binding_closure_gotcha():
    """Closures capture VARIABLES, not their value at creation time. In a
    loop, all closures end up sharing the loop variable's FINAL value
    unless you explicitly capture the current value as a default argument.
    """
    broken_funcs = [lambda: i for i in range(3)]
    broken_results = [f() for f in broken_funcs]  # [2, 2, 2], not [0, 1, 2]

    fixed_funcs = [lambda i=i: i for i in range(3)]  # default arg captures current i
    fixed_results = [f() for f in fixed_funcs]  # [0, 1, 2] as expected

    return broken_results, fixed_results


if __name__ == "__main__":
    print("mutable_default_argument_gotcha:")
    print(" ", mutable_default_argument_gotcha())

    print("\nshallow_vs_deep_copy (original, shallow, original2, deep):")
    print(" ", shallow_vs_deep_copy())

    print("\nis_vs_equals (value_equal, identity_equal, same_object):")
    print(" ", is_vs_equals())

    print("\ninteger_caching_gotcha (small_is_same, large_is_same):")
    print(" ", integer_caching_gotcha())

    print("\nlist_slicing_edge_cases:")
    for result in list_slicing_edge_cases():
        print(" ", result)

    print("\nlate_binding_closure_gotcha (broken_results, fixed_results):")
    print(" ", late_binding_closure_gotcha())
