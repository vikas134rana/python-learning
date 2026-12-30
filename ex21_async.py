# Lesson 21 (Part 1 of 2): async / await Basics
# Run this file with:  python ex21_async.py
# (Go slow! Part 2 will cover real production scenarios: errors, timeouts, Semaphore, to_thread.)

# TODO 1: Write an async function `fetch_data(name: str, delay: float) -> str`:
#   - print f"Start {name}"
#   - wait `delay` seconds WITHOUT blocking the event loop
#   - print f"Done {name}"
#   - return f"{name} loaded"

import time
import asyncio


async def fetch_data(name: str, delay: float):
    print(f"Start {name}")
    await asyncio.sleep(delay)
    print(f"Done {name}")
    return f"{name} loaded"


# TODO 2: Inside an async function `run_sequential()`:
#   - fetch ("users", 1) and THEN ("orders", 1) one after the other
#   - measure & print the elapsed time (Expected: ~2.0 seconds)
async def run_sequential():
    start = time.perf_counter()
    u1 = await fetch_data("users", 1)
    u2 = await fetch_data("orders", 1)
    print(f"{u1}->{u2}")
    print(f"Sequntial Total Time: {time.perf_counter() - start:.2f} s")


# TODO 3: Inside an async function `run_concurrent()`:
#   - fetch ("users", 1), ("orders", 1), and ("payments", 1) ALL AT ONCE
#   - measure & print all 3 results AND elapsed time (Expected: ~1.0 second!)
async def run_concurrent():
    start = time.perf_counter()
    u1, u2, u3 = await asyncio.gather(
        fetch_data("users", 1), fetch_data("orders", 1), fetch_data("payments", 1)
    )
    print(f"{u1}->{u2}->{u3}")
    print(f"Concurrent Total Time: {time.perf_counter() - start:.2f} s")


# TODO 4: Inside the `__main__` guard, run `run_sequential()` and then `run_concurrent()`.
#   (Bonus: print `fetch_data("test", 1)` WITHOUT awaiting it to see the coroutine object!)
if __name__ == "__main__":
    asyncio.run(run_sequential())
    asyncio.run(run_concurrent())
