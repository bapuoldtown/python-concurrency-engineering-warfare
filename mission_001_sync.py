import time
import os
import threading

from metrics import (
    TASKS_COMPLETED,
    TASKS_FAILED,
    ACTIVE_TASKS,
    TASK_DURATION,
    start_metrics
)


def fetch_data(task_id):
    ACTIVE_TASKS.inc() # Task starts
    try:
        with TASK_DURATION.time(): # Timere starts
            print(
                f"Task {task_id} started | "
                f"PID={os.getpid()} | "
                f"TID={threading.get_native_id()} | "
                f"Thread={threading.current_thread().name}"
            )
            time.sleep(1) # Simulated bloicking
            print(f"Task {task_id} completed")
        TASKS_COMPLETED.inc() #Task completed
        return task_id
    except Exception:
        TASKS_FAILED.inc()
        raise
    finally:
        ACTIVE_TASKS.dec()
        
    

def main():
    start_metrics()
    
    start = time.perf_counter()

    results = []

    for task_id in range(1, 1111):
        results.append(fetch_data(task_id))

    elapsed = time.perf_counter() - start
    print(f"Elapsed: {elapsed:.2f}s")
    print(f"Throughput: {30 / elapsed:.2f} tasks/sec")
    print("Benchmark completed. Metrics server running.")
    while True:
        time.sleep(1)


if __name__ == '__main__':
    main()