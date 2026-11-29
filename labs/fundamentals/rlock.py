import threading
lock=threading.RLock()

def inner():
    with lock:
        print("Nested acquisition by owning thread")

def outer():
    with lock:
        inner()

if __name__ == "__main__":
    outer()
