import asyncio
import sys
import time
from psycopg_pool import AsyncConnectionPool
from db_config import DB_CONFIG

async def process_request(worker_id,pool):
    print(f"Task {worker_id}: Requesting connection")
    start=time.monotonic()
    async with pool.connection() as conn:
        waited=time.monotonic()-start
        cursor=await conn.execute("SELECT pg_backend_pid()")
        pid=(await cursor.fetchone())[0]
        print(f"Task {worker_id}: Connection {pid}, waited {waited:.2f}s")
        await conn.execute("SELECT pg_sleep(2)")
    print(f"Task {worker_id}: Completed")

async def main():
    async with AsyncConnectionPool(kwargs=DB_CONFIG,min_size=3,max_size=3,timeout=15,open=False) as pool:
        await pool.wait()
        start=time.monotonic()
        await asyncio.gather(*(process_request(i,pool) for i in range(1,10)))
        print(f"Total execution time: {time.monotonic()-start:.2f}s")

if __name__ == "__main__":
    if sys.platform == "win32":
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
    asyncio.run(main())
