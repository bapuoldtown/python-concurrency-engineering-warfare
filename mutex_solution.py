import time
import threading

from concurrent.futures import ThreadPoolExecutor

balance = 1000

# Create one shared mutex.
lock = threading.Lock()


def withdraw(worker_id):

    global balance

    # Only one thread can enter this block at a time.
    with lock:

        current_balance = balance

        if current_balance >= 700:

            time.sleep(2)

            balance = current_balance - 700

            print(f"Worker {worker_id}: Approved")

        else:
            print(f"Worker {worker_id}: Rejected")

    # Mutex automatically released here.


with ThreadPoolExecutor(max_workers=2) as executor:
    list(executor.map(withdraw, [1, 2]))

print(f"Final balance: {balance}")