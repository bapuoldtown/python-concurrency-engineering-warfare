import threading 
def experiment(lock):
    # Identify whether we received a Lock or RLock.
    print(f"The lock type enetered is {type(lock).__name__}")
    # Acquire the lock for the first time.
    # Python automatically releases this acquisition
    # when we exit the with block.
    with lock:
        print("First acquisition successful")
        # The SAME thread attempts to 
        # the SAME lock for a second time.
        # Wait for a maximum of 2 seconds.
        # Returns True if acquired, False if timed out.
        acquired = lock.acquire(timeout=2)
        if acquired:
            print("Second acquisition successful")
            # Release the second acquisition explicitly.
            lock.release()
        else:
            print("Second acquisition timed out")
    # The with block automatically releases
    # the first acquisition here.
    print("Experiment completed")
  
if __name__ == "__main__":
    # Experiment 1: Ordinary non-reentrant lock.
    experiment(threading.Lock())
    # Experiment 2: Reentrant lock.
    experiment(threading.RLock())