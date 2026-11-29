import time
from concurrent.futures import ThreadPoolExecutor
from psycopg_pool import ConnectionPool
from db_config import DB_CONFIG

def process_request(worker_id,pool):
    start=time.monotonic()
    with pool.connection() as conn:
        waited=time.monotonic()-start
        pid=conn.execute("SELECT pg_backend_pid()").fetchone()[0]
        print(f"Worker {worker_id}: Connection {pid}, waited {waited:.2f}s")
        conn.execute("SELECT pg_sleep(2)")
    print(f"Worker {worker_id}: Connection returned")

def main():
    with ConnectionPool(kwargs=DB_CONFIG,min_size=3,max_size=3,timeout=15) as pool:
        pool.wait()
        start=time.monotonic()
        with ThreadPoolExecutor(max_workers=9) as executor:
            list(executor.map(lambda i:process_request(i,pool),range(1,10)))
        print(f"Total execution time: {time.monotonic()-start:.2f}s")

if __name__ == "__main__":
    main()
