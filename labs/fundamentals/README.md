# Python concurrency fundamentals
Supplementary runnable reconstructions of the concepts covered in the course, not byte-for-byte copies of local scripts. All use the standard library. Run from the repository root: uv run --no-project python labs/fundamentals/<file>.py.
- thread_pool.py: blocking I/O overlap
- process_pool.py: independent CPU workers, safe Windows entry point
- mutex.py: unsafe shared-memory read-modify-write versus protected critical section; delay increases race likelihood
- rlock.py: nested acquisition by the same thread
- semaphore.py: limit simultaneous operations
- asyncio_io.py: blocking versus nonblocking sleep
- thread_queue.py: bounded work queue
- asyncio_queue_simple.py: async bounded work queue
These examples have not been executed by the publisher. Actual timings depend on scheduling and hardware.
