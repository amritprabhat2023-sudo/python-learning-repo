"""
asyncio, part 2: Tasks (schedule-now vs schedule-later), asyncio.gather with
exception handling, and async context managers.
Builds on 03_asyncio_basics.py — read that one first.
"""

import asyncio
import time


# ---------------------------------------------------------------------------
# 1. Tasks: scheduling a coroutine to start running NOW, in the background
# ---------------------------------------------------------------------------
# `await some_coroutine()` runs and waits for it immediately.
# `asyncio.create_task(some_coroutine())` schedules it to start running
# concurrently right away, and gives you a handle you can await LATER.
# This is how you kick off several things and do other work in between.

async def fetch_data(name: str, delay: float) -> str:
    print(f"[{name}] fetching...")
    await asyncio.sleep(delay)
    print(f"[{name}] fetched")
    return f"data-from-{name}"


async def demo_create_task() -> None:
    task1 = asyncio.create_task(fetch_data("service-A", 0.3))
    task2 = asyncio.create_task(fetch_data("service-B", 0.3))

    # Both tasks are already running in the background at this point.
    print("Tasks started, doing other work while we wait...")
    await asyncio.sleep(0.1)
    print("...other work done, now waiting for the tasks to finish")

    result1 = await task1
    result2 = await task2
    print(f"Results: {result1}, {result2}\n")


# ---------------------------------------------------------------------------
# 2. Handling exceptions in concurrent coroutines
# ---------------------------------------------------------------------------
# By default, asyncio.gather raises the FIRST exception it sees and cancels
# nothing automatically for the others unless you handle it. Passing
# `return_exceptions=True` makes it collect exceptions as results instead of
# raising — useful when you want partial results even if one task fails.

async def flaky_fetch(name: str, should_fail: bool) -> str:
    await asyncio.sleep(0.1)
    if should_fail:
        raise ValueError(f"{name} failed!")
    return f"{name}-ok"


async def demo_gather_exceptions() -> None:
    results = await asyncio.gather(
        flaky_fetch("A", should_fail=False),
        flaky_fetch("B", should_fail=True),
        flaky_fetch("C", should_fail=False),
        return_exceptions=True,   # exceptions become items in the results list
    )
    for r in results:
        if isinstance(r, Exception):
            print(f"  -> failed with: {r!r}")
        else:
            print(f"  -> succeeded with: {r}")
    print()


# ---------------------------------------------------------------------------
# 3. Async context managers (`async with`)
# ---------------------------------------------------------------------------
# Just like a normal context manager needs __enter__/__exit__, an async
# context manager needs __aenter__/__aexit__. Useful for resources that need
# to await something to set up or tear down (e.g. a network connection).

class AsyncConnection:
    def __init__(self, name: str):
        self.name = name

    async def __aenter__(self):
        print(f"Opening connection to {self.name}...")
        await asyncio.sleep(0.1)  # simulate an async handshake
        print(f"Connected to {self.name}")
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        print(f"Closing connection to {self.name}...")
        await asyncio.sleep(0.05)
        print(f"Closed connection to {self.name}")
        return False  # don't suppress exceptions

    async def query(self, sql: str) -> str:
        await asyncio.sleep(0.05)
        return f"result-of({sql})"


async def demo_async_context_manager() -> None:
    async with AsyncConnection("test-db") as conn:
        result = await conn.query("SELECT 1")
        print(f"Query result: {result}")
    print("Connection block exited cleanly.\n")


# ---------------------------------------------------------------------------
# 4. Timeouts — don't wait forever
# ---------------------------------------------------------------------------

async def slow_operation() -> str:
    await asyncio.sleep(2)
    return "finished (you shouldn't see this in the demo)"


async def demo_timeout() -> None:
    try:
        result = await asyncio.wait_for(slow_operation(), timeout=0.3)
        print(result)
    except asyncio.TimeoutError:
        print("Operation timed out after 0.3s, as expected.\n")


async def main() -> None:
    await demo_create_task()
    await demo_gather_exceptions()
    await demo_async_context_manager()
    await demo_timeout()


if __name__ == "__main__":
    asyncio.run(main())
