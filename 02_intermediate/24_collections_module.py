"""
The `collections` module provides specialized container types that solve
common problems more cleanly than plain list/dict: Counter, defaultdict,
namedtuple, deque, and OrderedDict.
"""

from collections import Counter, defaultdict, namedtuple, deque, OrderedDict


if __name__ == "__main__":
    # --- Counter: counts hashable items, dict-like but built for tallying ---
    words = "the quick brown fox jumps over the lazy dog the fox runs".split()
    word_counts = Counter(words)
    print("Counter:", word_counts)
    print("Most common 2:", word_counts.most_common(2))
    print("Count of a missing word (no KeyError!):", word_counts["cat"])

    # --- defaultdict: auto-creates a default value for missing keys ---
    # Without defaultdict, grouping data below would need `if key not in dict: dict[key] = []`
    grouped = defaultdict(list)
    pairs = [("fruit", "apple"), ("veg", "carrot"), ("fruit", "banana")]
    for category, item in pairs:
        grouped[category].append(item)  # just works, no manual initialization
    print("\ndefaultdict grouping:", dict(grouped))

    # --- namedtuple: a lightweight, immutable class with named fields ---
    Point = namedtuple("Point", ["x", "y"])
    p1 = Point(3, 4)
    print(f"\nnamedtuple: {p1}, x={p1.x}, y={p1.y}")
    print(f"Still works like a regular tuple: p1[0]={p1[0]}")

    # --- deque: a double-ended queue, O(1) appends/pops from BOTH ends ---
    # A plain list's .pop(0) / .insert(0, x) is O(n) -- deque avoids that cost.
    dq = deque([1, 2, 3])
    dq.append(4)         # add to the right
    dq.appendleft(0)      # add to the left
    print(f"\ndeque after appends: {dq}")
    dq.pop()              # remove from the right
    dq.popleft()           # remove from the left
    print(f"deque after pops: {dq}")

    # --- OrderedDict: preserves insertion order (regular dict does too, since 3.7+,
    # but OrderedDict adds extra methods like move_to_end and compares order-sensitively) ---
    od = OrderedDict()
    od["first"] = 1
    od["second"] = 2
    od.move_to_end("first")
    print(f"\nOrderedDict after move_to_end('first'): {list(od.items())}")

    print("\nWhen to reach for each:")
    print("  Counter      -> tallying/counting occurrences")
    print("  defaultdict  -> grouping/accumulating without key-existence checks")
    print("  namedtuple   -> a quick, immutable, self-documenting record type")
    print("  deque        -> queues/stacks where you push/pop from BOTH ends often")
    print("  OrderedDict  -> order-sensitive equality or move_to_end() specifically")
