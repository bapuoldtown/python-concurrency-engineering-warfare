import asyncio
import time

async def work(i,blocking):
    if blocking:
        time.sleep(1)
    else:
        await asyncio.sleep(1)
    print(f"Task {i} complete")

async def main():
    for blocking in (True,False):
        start=time.monotonic()
        await asyncio.gather(*(work(i,blocking) for i in range(3)))
        print(f"Blocking={blocking}, elapsed={time.monotonic()-start:.2f}s")

if __name__ == "__main__":
    asyncio.run(main())
