"""
`itertools` provides fast, memory-efficient building blocks for working
with iterators: chaining, combinations, permutations, grouping, and
slicing -- all LAZY (they don't build full lists in memory unless you ask).
"""

from itertools import chain, product, permutations, combinations, groupby, islice


if __name__ == "__main__":
    # --- chain: concatenate multiple iterables into one, without copying ---
    a = [1, 2, 3]
    b = ["x", "y"]
    print("chain:", list(chain(a, b)))

    # --- product: cartesian product (all combinations, order matters, repeats allowed) ---
    sizes = ["S", "M", "L"]
    colors = ["red", "blue"]
    print("\nproduct (all size/color combos):")
    for combo in product(sizes, colors):
        print(" ", combo)

    # --- permutations: all possible ORDERINGS of a given length ---
    print("\npermutations of [1,2,3] taken 2 at a time:")
    print(" ", list(permutations([1, 2, 3], 2)))

    # --- combinations: like permutations, but order doesn't matter (no repeats) ---
    print("\ncombinations of [1,2,3] taken 2 at a time:")
    print(" ", list(combinations([1, 2, 3], 2)))

    # --- groupby: groups CONSECUTIVE equal elements -- input MUST be sorted first! ---
    people = [
        {"name": "Amrit", "dept": "QA"},
        {"name": "Riya", "dept": "QA"},
        {"name": "Sam", "dept": "Dev"},
        {"name": "Neha", "dept": "Dev"},
    ]
    print("\ngroupby department:")
    for dept, group in groupby(people, key=lambda person: person["dept"]):
        names = [p["name"] for p in group]
        print(f"  {dept}: {names}")

    # --- islice: slice a LAZY iterator/generator the way you'd slice a list ---
    def infinite_counter():
        n = 0
        while True:
            yield n
            n += 1

    print("\nislice on an infinite generator (first 5 values):")
    print(" ", list(islice(infinite_counter(), 5)))

    print("\nPitfall: groupby only groups elements that are ADJACENT and equal.")
    print("If the input isn't pre-sorted by the key, you get multiple small")
    print("groups instead of one combined group. Always sort first:")
    unsorted_people = [people[0], people[2], people[1], people[3]]  # QA, Dev, QA, Dev
    print("  Unsorted grouping (wrong, splits QA into two groups):")
    for dept, group in groupby(unsorted_people, key=lambda p: p["dept"]):
        print(f"    {dept}: {[p['name'] for p in group]}")
