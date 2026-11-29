import os
import time
import threading

from concurrent.futures import (
    ThreadPoolExecutor,
    ProcessPoolExecutor
)

TASK_COUNT = 8
MAX_WORKERS = 4


def calculate(task_id):

    print(
        f"Task {task_id} | "
        f"PID={os.getpid()} | "
        f"TID={threading.get_native_id()}",
        flush=True
    )

    result = sum(
        i * i for i in range(5_000_000)
    )

    return result


def benchmark(strategy):

    start = time.perf_counter()

    if strategy == "sync":

        results = [
            calculate(i)
            for i in range(TASK_COUNT)
        ]

    elif strategy == "threads":

        with ThreadPoolExecutor(
            max_workers=MAX_WORKERS
        ) as executor:

            results = list(
                executor.map(
                    calculate,
                    range(TASK_COUNT)
                )
            )

    elif strategy == "processes":

        with ProcessPoolExecutor(
            max_workers=MAX_WORKERS
        ) as executor:

            results = list(
                executor.map(
                    calculate,
                    range(TASK_COUNT)
                )
            )

    elapsed = time.perf_counter() - start

    print(f"\nStrategy: {strategy}")
    print(f"Completed: {len(results)}")
    print(f"Elapsed: {elapsed:.3f}s")
    print(f"Throughput: {len(results) / elapsed:.2f} tasks/sec")
    print("-" * 50)

    return results


if __name__ == "__main__":

    print(f"Parent PID: {os.getpid()}")
    print(f"Logical CPUs: {os.cpu_count()}")

    sync_results = benchmark("sync")
    thread_results = benchmark("threads")
    process_results = benchmark("processes")

    assert sync_results == thread_results == process_results

    print("All strategies produced identical results.")