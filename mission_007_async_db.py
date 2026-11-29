import sys
import time
import asyncio

from psycopg_pool import AsyncConnectionPool
from db_config import DB_CONFIG


async def process_request(worker_id, pool):

    print(f"Task {worker_id}: Requesting connection")

    start = time.monotonic()

    # Asynchronously borrow a database connection.
    async with pool.connection() as conn:

        waited = time.monotonic() - start

        # Retrieve the PostgreSQL backend PID.
        cursor = await conn.execute(
            "SELECT pg_backend_pid()"
        )

        pid = (await cursor.fetchone())[0]

        print(
            f"Task {worker_id}: "
            f"Connection {pid}, waited {waited:.2f}s"
        )

        # Simulate database I/O.
        await conn.execute("SELECT pg_sleep(2)")

    # Connection returned to the pool.
    print(f"Task {worker_id}: Completed")


async def main():

    # Create three reusable async connections.
    async with AsyncConnectionPool(
        kwargs=DB_CONFIG,
        min_size=3,
        max_size=3,
        timeout=15,
        open=False
    ) as pool:

        await pool.wait()

        start = time.monotonic()

        # Create nine concurrent coroutines.
        tasks = [
            process_request(i, pool)
            for i in range(1, 10)
        ]

        # Execute concurrently.
        await asyncio.gather(*tasks)

        elapsed = time.monotonic() - start

        print(f"\nTotal execution time: {elapsed:.2f}s")


if __name__ == "__main__":
    # Psycopg async requires SelectorEventLoop on Windows.
    if sys.platform == "win32":
        asyncio.set_event_loop_policy(
            asyncio.WindowsSelectorEventLoopPolicy()
        )
    asyncio.run(main())