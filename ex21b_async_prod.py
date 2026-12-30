# Lesson 21 (Part 2 of 2): Production Async Scenarios (#4–#9)
# Run this file with:  python ex21b_async_prod.py
# (No hints — try from memory / your Lesson 21 notes!)

import asyncio
import time


# Helper used across several TODOs:
async def fetch_api(name: str, delay: float = 0.5, should_fail: bool = False) -> str:
    print(f"Start {name}")
    await asyncio.sleep(delay)
    if should_fail:
        raise RuntimeError(f"{name} API failed!")
    print(f"Done {name}")
    return f"{name} ok"


# Blocking legacy function (like `requests.get` or `boto3`) for TODO 1:
def legacy_sync_call(name: str) -> str:
    print(f"Start sync {name}")
    time.sleep(1)
    print(f"Done sync {name}")
    return f"{name} sync ok"


# TODO 1 (Scenario #4 — asyncio.to_thread):
#   Run `legacy_sync_call("s3")` AND `fetch_api("users", 1)` CONCURRENTLY
#   without freezing the event loop. Print both results & elapsed time (~1.0s, NOT 2.0s!).
async def todo1():
    start = time.perf_counter()
    await asyncio.gather(
        asyncio.to_thread(legacy_sync_call, "s3"), fetch_api("users", 1)
    )
    print(f"Sequntial Total Time: {time.perf_counter() - start:.2f} s")


# TODO 2 (Scenario #5 — return_exceptions=True):
#   Run fetch_api("users", 0.3), fetch_api("orders", 0.3, should_fail=True),
#   and fetch_api("payments", 0.3) concurrently WITHOUT crashing.
#   Loop through results:
#     - if it's an Exception, print f"FAILED: {r}"
#     - otherwise, print f"SUCCESS: {r}"
async def todo2():
    start = time.perf_counter()
    result = await asyncio.gather(
        fetch_api("users", 0.3),
        fetch_api("orders", 0.3, should_fail=True),
        fetch_api("payments", 0.3),
        return_exceptions=True,
    )
    print(f"todo2 Total Time: {time.perf_counter() - start:.2f} s")

    for r in result:
        if isinstance(r, Exception):
            print(f"Failed: {r}")
        else:
            print(f"OK: {r}")


# TODO 3 (Scenario #6 — asyncio.TaskGroup):
#   Use a TaskGroup to run fetch_api("profile", 0.3) and fetch_api("settings", 0.3).
#   After the block exits, print both results.
async def todo3():
    start = time.perf_counter()
    try:
        async with asyncio.TaskGroup() as tg:
            t1 = tg.create_task(fetch_api("profile", 0.3, True))
            t2 = tg.create_task(fetch_api("settings", 0.3))
        print(t1.result(), t2.result())
    except ExceptionGroup as e:
        print(f"todo3 failed {e}")
    print(f"todo3 Total Time: {time.perf_counter() - start:.2f} s")


# TODO 4 (Scenario #7 — asyncio.wait_for timeout):
#   Call fetch_api("slow_db", delay=3.0) with a timeout of 0.5 seconds.
#   Catch the timeout error and print "slow_db timed out!".
async def todo4():
    start = time.perf_counter()
    try:
        data = await asyncio.wait_for(fetch_api("slow_db", delay=3.0), timeout=1.5)
    except TimeoutError:
        print("API timed out!")
    print(f"todo4 Total Time: {time.perf_counter() - start:.2f} s")


# TODO 5 (Scenario #8 — asyncio.Semaphore rate limiting):
#   Fetch items ["item-1", "item-2", "item-3", "item-4", "item-5", "item-6"] (0.5s each),
#   allowing AT MOST 2 requests running at the same time.
#   Print elapsed time (Expected: ~1.5s = 3 batches of 2!).
sem = asyncio.Semaphore(3)


async def safe_fetch(item: str) -> str:
    async with sem:
        return await fetch_api(item, 0.5)


async def todo5():
    start = time.perf_counter()
    items = ["item-1", "item-2", "item-3", "item-4", "item-5", "item-6"]
    await asyncio.gather(*(safe_fetch(i) for i in items))
    print(f"todo5 Total Time: {time.perf_counter() - start:.2f} s")


# TODO 6 (Scenario #9 — asyncio.create_task):
#   Start fetch_api("analytics", 0.5) in the background (don't await immediately),
#   print "Doing other work...",
#   then await the task and print its result.
async def todo6():
    start = time.perf_counter()
    task1 = asyncio.create_task(fetch_api("analytics", 0.5))
    print("Doing other work...")
    await task1
    print(f"todo6 Total Time: {time.perf_counter() - start:.2f} s")


async def main():
    # Call each TODO function here as you complete it!
    await todo1()
    await todo2()
    await todo3()
    await todo4()
    await todo5()
    await todo6()
    pass


if __name__ == "__main__":
    asyncio.run(main())
