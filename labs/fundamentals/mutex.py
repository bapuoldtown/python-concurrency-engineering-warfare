import time
import threading
from concurrent.futures import ThreadPoolExecutor
from contextlib import nullcontext

def experiment(protected):
    balance=1000
    lock=threading.Lock()
    def withdraw(i):
        nonlocal balance
        with (lock if protected else nullcontext()):
            current=balance
            if current>=700:
                time.sleep(2)
                balance=current-700
                return True
            return False
    with ThreadPoolExecutor(max_workers=2) as pool:
        approved=sum(pool.map(withdraw,[1,2]))
    print(f"Mutex={protected}, approved={approved}, balance={balance}")

if __name__ == "__main__":
    experiment(False)
    experiment(True)
