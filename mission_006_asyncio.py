import asyncio
import time
import os
import threading

from metrics import (
    start_metrics,
    ACTIVE_TASKS,
    TASKS_COMPLETED,
    TASKS_FAILED,
    TASK_DURATION
)


# Define a coroutine function.
async def fetch_data(task_id):

    ACTIVE_TASKS.inc()

    try:

        with TASK_DURATION.time():

            print(
                f"Task {task_id} started | "
                f"PID={os.getpid()} | "
                f"TID={threading.get_native_id()}"
            )

            # Non-blocking simulated I/O.
            # The coroutine suspends here,
            # allowing other coroutines to progress.
            await asyncio.sleep(1)

            print(f"Task {task_id} completed")

        TASKS_COMPLETED.inc()

        return task_id

    except Exception:

        TASKS_FAILED.inc()
        raise

    finally:

        ACTIVE_TASKS.dec()


async def main():

    # Start our Prometheus metrics endpoint.
    start_metrics()

    # Allow Prometheus to collect initial metrics.
    await asyncio.sleep(5)

    start = time.perf_counter()

    # Create 100 coroutine objects.
    tasks = [
        fetch_data(i)
        for i in range(1, 101)
    ]

    # Schedule the coroutines concurrently
    # and wait for their results.
    results = await asyncio.gather(*tasks)

    elapsed = time.perf_counter() - start

    print(f"Completed: {len(results)}")
    print(f"Elapsed: {elapsed:.3f}s")
    print(f"Throughput: {len(results) / elapsed:.2f}")

    # Keep our metrics endpoint available.
    while True:
        await asyncio.sleep(1)


if __name__ == "__main__":

    # Create and run the event loop.
    asyncio.run(main())