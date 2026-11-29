import time
import threading

from concurrent.futures import ThreadPoolExecutor
from prometheus_client import Gauge, Histogram

from metrics import (
    start_metrics,
    ACTIVE_TASKS,
    TASKS_COMPLETED,
    TASKS_FAILED,
    TASK_DURATION
)

# Only three threads can hold permits simultaneously.
semaphore = threading.BoundedSemaphore(3)

WAITING_THREADS = Gauge(
    "semaphore_waiting_threads",
    "Threads attempting to acquire permits"
)

WAIT_DURATION = Histogram(
    "semaphore_wait_seconds",
    "Time spent acquiring a permit"
)


def process_request(task_id):

    # Thread is attempting to acquire a permit.
    WAITING_THREADS.inc()

    start = time.perf_counter()

    # Automatically acquires a semaphore permit.
    # Blocks if all three permits are occupied.
    with semaphore:

        WAITING_THREADS.dec()

        WAIT_DURATION.observe(
            time.perf_counter() - start
        )

        ACTIVE_TASKS.inc()

        try:

            with TASK_DURATION.time():

                print(f"Task {task_id} executing")

                # Simulate a database operation.
                time.sleep(1)

                print(f"Task {task_id} completed")

            TASKS_COMPLETED.inc()

        except Exception:

            TASKS_FAILED.inc()
            raise

        finally:

            ACTIVE_TASKS.dec()

    # Exiting 'with semaphore' automatically
    # releases the permit.


def main():

    start_metrics()

    # Allow Prometheus to scrape initial metrics.
    time.sleep(5)

    start = time.perf_counter()

    # Ten workers, but only three simultaneous
    # downstream operations.
    with ThreadPoolExecutor(max_workers=10) as executor:

        list(executor.map(process_request, range(60)))

    elapsed = time.perf_counter() - start

    print(f"Elapsed: {elapsed:.3f}s")
    print(f"Throughput: {60 / elapsed:.2f} tasks/sec")

    # Keep metrics available for Grafana.
    while True:
        time.sleep(1)


if __name__ == "__main__":
    main()