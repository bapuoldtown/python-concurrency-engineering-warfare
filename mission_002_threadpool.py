import time
from concurrent.futures import ThreadPoolExecutor
from mission_001_sync import fetch_data

from metrics import start_metrics

def main():
    start_metrics()
    time.sleep(5)
    start = time.perf_counter()
    with ThreadPoolExecutor(max_workers=5) as exec:
        results = list(exec.map(fetch_data, range(1, 1111)))
    elapsed = time.perf_counter() - start
    print(f"Completed: {len(results)}")
    print(f"Elapsed: {elapsed:.3f}s")
    print(f"Throughput: {len(results) / elapsed:.2f} tasks/sec")
    while True:
        time.sleep(1)

if __name__ == "__main__":
    main()
    