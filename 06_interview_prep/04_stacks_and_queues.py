"""
Stacks & Queues: implementing both with built-in Python containers,
plus two classic interview use cases.

Stack = LIFO (last in, first out). Queue = FIFO (first in, first out).
Key gotcha: use collections.deque for queues, NOT list.pop(0), because
popping from the front of a list is O(n) while deque.popleft() is O(1).
"""

from collections import deque


class Stack:
    """Backed by a plain Python list — append/pop from the end are both O(1)."""

    def __init__(self):
        self._items = []

    def push(self, item):
        self._items.append(item)

    def pop(self):
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self._items[-1]

    def is_empty(self):
        return len(self._items) == 0

    def __len__(self):
        return len(self._items)


class Queue:
    """Backed by collections.deque — append/popleft are both O(1).
    (A plain list would make dequeuing O(n) because every remaining
    element has to shift left.)
    """

    def __init__(self):
        self._items = deque()

    def enqueue(self, item):
        self._items.append(item)

    def dequeue(self):
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        return self._items.popleft()

    def peek(self):
        if self.is_empty():
            raise IndexError("peek from empty queue")
        return self._items[0]

    def is_empty(self):
        return len(self._items) == 0

    def __len__(self):
        return len(self._items)


def is_balanced_parentheses(expression):
    """Classic stack use case: push opening brackets, pop and match on
    closing brackets. O(n) time, O(n) space.
    """
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = Stack()

    for char in expression:
        if char in "([{":
            stack.push(char)
        elif char in ")]}":
            if stack.is_empty() or stack.pop() != pairs[char]:
                return False

    return stack.is_empty()  # every opener must have been matched


def simulate_print_queue(jobs):
    """Classic queue use case: process jobs strictly in arrival order,
    like a printer spooler or a customer service line.
    """
    queue = Queue()
    for job in jobs:
        queue.enqueue(job)

    processed_order = []
    while not queue.is_empty():
        processed_order.append(queue.dequeue())
    return processed_order


def evaluate_postfix(tokens):
    """Bonus classic: evaluate a postfix (Reverse Polish Notation) expression
    using a stack. E.g. ["2", "3", "+", "4", "*"] means (2 + 3) * 4 = 20.
    """
    stack = Stack()
    operators = {
        "+": lambda a, b: a + b,
        "-": lambda a, b: a - b,
        "*": lambda a, b: a * b,
        "/": lambda a, b: a / b,
    }

    for token in tokens:
        if token in operators:
            b = stack.pop()  # order matters: second operand popped first
            a = stack.pop()
            stack.push(operators[token](a, b))
        else:
            stack.push(float(token))

    return stack.pop()


if __name__ == "__main__":
    s = Stack()
    s.push(1)
    s.push(2)
    s.push(3)
    print("stack peek:", s.peek())
    print("stack pop:", s.pop())
    print("stack size after pop:", len(s))

    q = Queue()
    q.enqueue("a")
    q.enqueue("b")
    q.enqueue("c")
    print("queue peek:", q.peek())
    print("queue dequeue:", q.dequeue())
    print("queue size after dequeue:", len(q))

    print("is_balanced_parentheses('([{}])'):", is_balanced_parentheses("([{}])"))
    print("is_balanced_parentheses('([)]'):", is_balanced_parentheses("([)]"))

    print("simulate_print_queue(['doc1', 'doc2', 'doc3']):",
          simulate_print_queue(["doc1", "doc2", "doc3"]))

    print("evaluate_postfix(['2','3','+','4','*']):",
          evaluate_postfix(["2", "3", "+", "4", "*"]))
