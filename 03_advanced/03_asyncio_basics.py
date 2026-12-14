"""
asyncio basics: `async`/`await`, coroutines, and the event loop.
asyncio gives you concurrency on a SINGLE thread by cooperatively switching
between tasks whenever one of them is waiting (e.g. on `await asyncio.sleep`,
a network call, etc.) instead of using OS threads or processes.
"""

import asyncio
import time


# ---------------------------------------------------------------------------
# 1. A coroutine function
# ---------------------------------------------------------------------------
# `async def` defines a coroutine function. Calling it does NOT run the code
# immediately — it returns a coroutine OBJECT that must be awaited or
# scheduled on the event loop.

async def say_hello(name: str, delay: float) -> str:
    print(f"[{name}] starting, will take {delay}s")
    await asyncio.sleep(delay)  # non-blocking "sleep" — yields control back to the event loop
    print(f"[{name}] done")
    return f"Hello, {name}!"


async def demo_single_coroutine() -> None:
    result = await say_hello("Alice", 0.2)
    print(f"Result: {result}\n")


# ---------------------------------------------------------------------------
# 2. Running things sequentially (no real concurrency) — the common mistake
# ---------------------------------------------------------------------------

async def demo_sequential_awaits() -> None:
    start = time.perf_counter()
    await say_hello("Bob", 0.3)
    await say_hello("Carol", 0.3)
    elapsed = time.perf_counter() - start
    print(f"Sequential awaits took {elapsed:.2f}s (roughly 0.3 + 0.3 = 0.6s)\n")


# ---------------------------------------------------------------------------
# 3. Real concurrency with asyncio.gather
# ---------------------------------------------------------------------------
# `asyncio.gather` schedules multiple coroutines to run concurrently on the
# same event loop. While one is "sleeping" (waiting on I/O), another can run.

async def demo_concurrent_gather() -> None:
    start = time.perf_counter()
    results = await asyncio.gather(
        say_hello("Dave", 0.3),
        say_hello("Erin", 0.3),
    )
    elapsed = time.perf_counter() - start
    print(f"Concurrent gather took {elapsed:.2f}s (roughly max(0.3, 0.3) = 0.3s)")
    print(f"Results: {results}\n")


# ---------------------------------------------------------------------------
# 4. Why asyncio.sleep, not time.sleep, inside async code
# ---------------------------------------------------------------------------
# time.sleep() BLOCKS the entire thread, including the event loop, so nothing
# else can run during that time — it defeats the purpose of asyncio.
# asyncio.sleep() suspends only the current coroutine and lets the event loop
# run other coroutines in the meantime.

async def demo_blocking_vs_nonblocking() -> None:
    async def bad_sleep():
        time.sleep(0.3)   # BLOCKS everything — don't do this in async code
        return "bad"

    async def good_sleep():
        await asyncio.sleep(0.3)  # lets other coroutines run meanwhile
        return "good"

    start = time.perf_counter()
    await asyncio.gather(bad_sleep(), bad_sleep())
    bad_time = time.perf_counter() - start

    start = time.perf_counter()
    await asyncio.gather(good_sleep(), good_sleep())
    good_time = time.perf_counter() - start

    print(f"time.sleep inside async (blocks):    {bad_time:.2f}s (no concurrency benefit)")
    print(f"asyncio.sleep inside async (yields):  {good_time:.2f}s (true concurrency)")


async def main() -> None:
    await demo_single_coroutine()
    await demo_sequential_awaits()
    await demo_concurrent_gather()
    await demo_blocking_vs_nonblocking()


if __name__ == "__main__":
    # asyncio.run() creates an event loop, runs main() until it completes,
    # then closes the loop. This is the standard entry point for async programs.
    asyncio.run(main())
