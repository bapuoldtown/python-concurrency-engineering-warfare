import time
from concurrent.futures import ThreadPoolExecutor

def work(i):
    time.sleep(1)  # Simulate blocking I/O
    return i

if __name__ == "__main__":
    start=time.monotonic()
    with ThreadPoolExecutor(max_workers=4) as pool:
        print(list(pool.map(work,range(8))))
    print(f"Elapsed: {time.monotonic()-start:.2f}s")
