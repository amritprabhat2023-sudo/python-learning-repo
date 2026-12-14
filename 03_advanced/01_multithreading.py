"""
Multithreading in Python: creating threads with the `threading` module,
understanding the GIL (Global Interpreter Lock), and protecting shared
state with a Lock.
"""

import threading
import time

# ---------------------------------------------------------------------------
# 1. Creating and starting threads
# ---------------------------------------------------------------------------
# A thread lets a function run "at the same time" as the rest of your program.
# Under the hood, CPython threads are real OS threads, but only ONE of them
# can execute Python bytecode at a time because of the GIL (see below).

def greet(name: str, delay: float) -> None:
    time.sleep(delay)  # simulate some work (e.g. waiting on I/O)
    print(f"Hello, {name}! (from thread {threading.current_thread().name})")


def demo_basic_threads() -> None:
    threads = [
        threading.Thread(target=greet, args=(f"user-{i}", 0.1 * i))
        for i in range(3)
    ]
    for t in threads:
        t.start()          # schedule the thread to run
    for t in threads:
        t.join()            # wait for it to finish before moving on
    print("All greeting threads finished.\n")


# ---------------------------------------------------------------------------
# 2. The GIL (Global Interpreter Lock)
# ---------------------------------------------------------------------------
# CPython (the standard Python interpreter) has a GIL: only one thread can
# execute Python bytecode at any instant, even on a multi-core machine.
#
# This means:
#   - Threads DO help for I/O-bound work (network calls, file reads, sleeping)
#     because a thread releases the GIL while it's waiting.
#   - Threads do NOT help for CPU-bound work (heavy math loops) because they
#     take turns on a single core anyway. For that, use `multiprocessing`
#     instead (see 02_multiprocessing.py).

def cpu_bound_work(n: int) -> int:
    total = 0
    for i in range(n):
        total += i * i
    return total


def demo_gil_effect() -> None:
    n = 5_000_000

    start = time.perf_counter()
    cpu_bound_work(n)
    cpu_bound_work(n)
    sequential_time = time.perf_counter() - start

    start = time.perf_counter()
    t1 = threading.Thread(target=cpu_bound_work, args=(n,))
    t2 = threading.Thread(target=cpu_bound_work, args=(n,))
    t1.start(); t2.start()
    t1.join(); t2.join()
    threaded_time = time.perf_counter() - start

    print(f"Sequential (2 calls, 1 thread): {sequential_time:.3f}s")
    print(f"Threaded   (2 calls, 2 threads): {threaded_time:.3f}s")
    print("Notice threading barely helps here -> that's the GIL for CPU-bound work.\n")


# ---------------------------------------------------------------------------
# 3. Race conditions and Lock
# ---------------------------------------------------------------------------
# Even though only one thread runs Python bytecode at a time, the interpreter
# can switch between threads mid-operation (e.g. in the middle of `counter += 1`,
# which is actually read -> add -> write, three separate steps). If two threads
# interleave those steps, updates can be lost. This is a "race condition".

counter = 0

def increment_unsafe(times: int) -> None:
    global counter
    for _ in range(times):
        counter += 1  # NOT atomic: read, add 1, write back


def demo_race_condition() -> None:
    global counter
    counter = 0
    threads = [threading.Thread(target=increment_unsafe, args=(100_000,)) for _ in range(4)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    print(f"Expected 400000, got (unsafe): {counter}  <- often wrong due to race condition")


counter_safe = 0
lock = threading.Lock()

def increment_safe(times: int) -> None:
    global counter_safe
    for _ in range(times):
        with lock:          # only one thread can hold the lock at a time
            counter_safe += 1


def demo_lock_fix() -> None:
    global counter_safe
    counter_safe = 0
    threads = [threading.Thread(target=increment_safe, args=(100_000,)) for _ in range(4)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    print(f"Expected 400000, got (safe):   {counter_safe}  <- always correct with a Lock")


if __name__ == "__main__":
    demo_basic_threads()
    demo_gil_effect()
    demo_race_condition()
    demo_lock_fix()
