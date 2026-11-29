import threading
import time
from concurrent.futures import ThreadPoolExecutor
slots=threading.Semaphore(3)

def work(i):
    with slots:
        print(f"Worker {i} entered")
        time.sleep(1)
        print(f"Worker {i} finished")

if __name__ == "__main__":
    with ThreadPoolExecutor(max_workers=9) as pool:
        list(pool.map(work,range(9)))
