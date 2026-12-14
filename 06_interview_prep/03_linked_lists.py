"""
Linked Lists: building a singly linked list from scratch.

Python code rarely needs a hand-rolled linked list (lists/deques cover
almost every use case), but interviews test them heavily because they
force you to reason about pointers/references without indexing.
"""


class Node:
    def __init__(self, value):
        self.value = value
        self.next = None  # reference to the next Node, or None at the tail


class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, value):
        """Add to the end. O(n) here because we walk to the tail each time
        (a production implementation would also keep a `tail` pointer for O(1)).
        """
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next is not None:
            current = current.next
        current.next = new_node

    def prepend(self, value):
        """Add to the front. O(1) — just repoint the head."""
        new_node = Node(value)
        new_node.next = self.head
        self.head = new_node

    def delete(self, value):
        """Remove the first node matching value. O(n) time.
        Care needed for deleting the head vs. an interior node.
        """
        if self.head is None:
            return False

        if self.head.value == value:
            self.head = self.head.next
            return True

        current = self.head
        while current.next is not None:
            if current.next.value == value:
                current.next = current.next.next  # skip over the matched node
                return True
            current = current.next
        return False

    def find(self, value):
        """O(n) time — linked lists have no random access, unlike arrays."""
        current = self.head
        index = 0
        while current is not None:
            if current.value == value:
                return index
            current = current.next
            index += 1
        return -1

    def reverse(self):
        """Reverse the list in place by walking forward and flipping each
        node's `next` pointer to point backward. O(n) time, O(1) space.
        """
        previous = None
        current = self.head
        while current is not None:
            next_node = current.next   # save before we overwrite it
            current.next = previous    # flip the pointer
            previous = current         # advance previous
            current = next_node        # advance current
        self.head = previous

    def to_list(self):
        """Convert to a plain Python list — handy for printing/testing."""
        result = []
        current = self.head
        while current is not None:
            result.append(current.value)
            current = current.next
        return result

    def has_cycle(self):
        """Floyd's cycle detection (tortoise and hare): a slow pointer moves
        one step, a fast pointer moves two steps. If they ever meet, there's
        a cycle. O(n) time, O(1) space — no need for a visited-set.
        """
        slow = fast = self.head
        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next
            if slow is fast:
                return True
        return False

    def middle_node(self):
        """Fast/slow pointer trick: when fast reaches the end, slow is at
        the middle. One pass, O(n) time, O(1) space.
        """
        slow = fast = self.head
        while fast is not None and fast.next is not None:
            slow = slow.next
            fast = fast.next.next
        return slow.value if slow else None


if __name__ == "__main__":
    ll = LinkedList()
    for value in [1, 2, 3, 4, 5]:
        ll.append(value)
    print("after appends:", ll.to_list())

    ll.prepend(0)
    print("after prepend(0):", ll.to_list())

    ll.delete(3)
    print("after delete(3):", ll.to_list())

    print("find(4):", ll.find(4))
    print("find(99):", ll.find(99))

    print("middle_node:", ll.middle_node())

    ll.reverse()
    print("after reverse:", ll.to_list())

    print("has_cycle (should be False):", ll.has_cycle())

    # Manually create a cycle to demonstrate detection: last node -> head
    cyclic = LinkedList()
    for value in [10, 20, 30]:
        cyclic.append(value)
    current = cyclic.head
    while current.next is not None:
        current = current.next
    current.next = cyclic.head  # tail points back to head, creating a cycle
    print("has_cycle on cyclic list (should be True):", cyclic.has_cycle())
