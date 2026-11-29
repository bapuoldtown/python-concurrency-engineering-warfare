import queue
import threading
import time

def main():
    jobs=queue.Queue(maxsize=2)
    def consumer():
        while True:
            item=jobs.get()
            try:
                if item is None:
                    return
                time.sleep(1)
                print(f"Consumed {item}")
            finally:
                jobs.task_done()
    worker=threading.Thread(target=consumer)
    worker.start()
    for i in range(1,6):
        jobs.put(i)
        print(f"Produced {i}")
    jobs.put(None)
    jobs.join()
    worker.join()

if __name__ == "__main__":
    main()
