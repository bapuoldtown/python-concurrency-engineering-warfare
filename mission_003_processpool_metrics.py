import os
import time

from concurrent.futures import (
    ProcessPoolExecutor,
    as_completed
)

from metrics import (
    TASKS_COMPLETED,
    TASKS_FAILED,
    TASK_DURATION,
    start_metrics
)

from prometheus_client import Gauge


PENDING_TASKS = Gauge(
    "pending_process_tasks",
    "Submitted process tasks not yet collected"
)

TASK_COUNT = 40
MAX_WORKERS = 4


def calculate(task_id):

    start = time.perf_counter()

    result = sum(
        i * i for i in range(5_000_000)
    )

    return {
        "task_id": task_id,
        "pid": os.getpid(),
        "result": result,
        "duration": time.perf_counter() - start
    }


def main():

    start_metrics()

    time.sleep(5)

    start = time.perf_counter()
    worker_pids = set()

    with ProcessPoolExecutor(
        max_workers=MAX_WORKERS
    ) as executor:

        futures = []

        for task_id in range(TASK_COUNT):

            future = executor.submit(
                calculate, task_id
            )

            futures.append(future)
            PENDING_TASKS.inc()

        for future in as_completed(futures):

            try:

                data = future.result()

                TASKS_COMPLETED.inc()

                TASK_DURATION.observe(
                    data["duration"]
                )

                worker_pids.add(data["pid"])

                print(
                    f"Task={data['task_id']} | "
                    f"PID={data['pid']} | "
                    f"Duration={data['duration']:.3f}s"
                )

            except Exception as error:

                TASKS_FAILED.inc()
                print(f"Task failed: {error}")

            finally:

                PENDING_TASKS.dec()

    elapsed = time.perf_counter() - start

    print(f"Elapsed: {elapsed:.3f}s")
    print(f"Worker PIDs: {worker_pids}")
    print(f"Unique workers: {len(worker_pids)}")

    while True:
        time.sleep(1)


if __name__ == "__main__":
    main()