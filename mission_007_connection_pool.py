import time

from concurrent.futures import ThreadPoolExecutor
from psycopg_pool import ConnectionPool
from db_config import DB_CONFIG


def process_request(worker_id, pool):

    print(f"Worker {worker_id}: Requesting connection")

    start = time.monotonic()

    # Borrow a connection from the pool.
    with pool.connection() as conn:

        waited = time.monotonic() - start

        # Identify the PostgreSQL backend connection.
        pid = conn.execute(
            "SELECT pg_backend_pid()"
        ).fetchone()[0]

        print(
            f"Worker {worker_id}: "
            f"Acquired connection {pid}, "
            f"waited {waited:.2f}s"
        )

        # Simulate a slow database query.
        conn.execute("SELECT pg_sleep(2)")

    # Connection is returned to the pool.
    print(f"Worker {worker_id}: Connection returned")


def main():

    # Maintain a pool of three connections.
    with ConnectionPool(
        kwargs=DB_CONFIG,
        min_size=3,
        max_size=3,
        timeout=15
    ) as pool:

        # Ensure connections are ready.
        pool.wait()

        start = time.monotonic()

        # Nine concurrent Python workers.
        with ThreadPoolExecutor(max_workers=9) as executor:

            list(executor.map(
                lambda worker: process_request(worker, pool),
                range(1, 10)
            ))

        elapsed = time.monotonic() - start

        print(f"\nTotal execution time: {elapsed:.2f}s")


if __name__ == "__main__":
    main()