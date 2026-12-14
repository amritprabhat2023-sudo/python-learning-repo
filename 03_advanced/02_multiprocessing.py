"""
Multiprocessing in Python: the `multiprocessing` module gives each worker
its own Python interpreter and memory space, so it sidesteps the GIL
entirely. This is the right tool for CPU-bound work (see 01_multithreading.py
for why threads don't help there).
"""

import multiprocessing
import time


# ---------------------------------------------------------------------------
# 1. Why multiprocessing instead of threading?
# ---------------------------------------------------------------------------
# - threading: many threads, ONE process, ONE GIL -> good for I/O-bound work.
# - multiprocessing: many processes, each with its OWN interpreter and GIL
#   -> good for CPU-bound work, because they truly run in parallel on
#   different cores.
# Cost: processes are heavier to start and don't share memory automatically
# (you must explicitly pass data between them).

def cpu_bound_work(n: int) -> int:
    total = 0
    for i in range(n):
        total += i * i
    return total


def demo_process_vs_sequential() -> None:
    n = 5_000_000

    start = time.perf_counter()
    cpu_bound_work(n)
    cpu_bound_work(n)
    sequential_time = time.perf_counter() - start

    start = time.perf_counter()
    p1 = multiprocessing.Process(target=cpu_bound_work, args=(n,))
    p2 = multiprocessing.Process(target=cpu_bound_work, args=(n,))
    p1.start(); p2.start()
    p1.join(); p2.join()
    parallel_time = time.perf_counter() - start

    print(f"Sequential (2 calls):            {sequential_time:.3f}s")
    print(f"Multiprocessing (2 processes):   {parallel_time:.3f}s")
    print("On a multi-core machine this should be noticeably faster than threading.\n")


# ---------------------------------------------------------------------------
# 2. Getting results back with a Pool
# ---------------------------------------------------------------------------
# Process objects don't return values directly (they just run and exit).
# `multiprocessing.Pool` manages a set of worker processes and gives you
# `.map()` to collect return values, similar to the builtin `map()`.

def square(x: int) -> int:
    return x * x


def demo_pool_map() -> None:
    numbers = list(range(10))
    # `with` ensures the pool's worker processes are cleaned up afterwards.
    with multiprocessing.Pool(processes=4) as pool:
        results = pool.map(square, numbers)
    print(f"Squares computed in parallel: {results}\n")


# ---------------------------------------------------------------------------
# 3. Sharing data between processes
# ---------------------------------------------------------------------------
# Processes don't share memory, so a plain global variable won't be visible
# across them (unlike with threads). Use multiprocessing.Value / Array / Queue
# for that.

def worker_with_queue(q: multiprocessing.Queue, value: int) -> None:
    q.put(value * value)


def demo_queue_communication() -> None:
    q: multiprocessing.Queue = multiprocessing.Queue()
    processes = [
        multiprocessing.Process(target=worker_with_queue, args=(q, i))
        for i in range(5)
    ]
    for p in processes:
        p.start()
    for p in processes:
        p.join()

    results = []
    while not q.empty():
        results.append(q.get())
    print(f"Results collected via Queue (order may vary): {sorted(results)}")


if __name__ == "__main__":
    # On Windows, code that starts new processes MUST be guarded by
    # `if __name__ == "__main__":` — otherwise each spawned process would
    # re-import this file and try to spawn more processes infinitely.
    demo_process_vs_sequential()
    demo_pool_map()
    demo_queue_communication()
