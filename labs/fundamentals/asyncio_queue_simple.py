import asyncio

async def producer(queue):
    for i in range(1,6):
        await queue.put(i)
        print(f"Produced {i}")

async def consumer(queue):
    for _ in range(5):
        item=await queue.get()
        await asyncio.sleep(1)
        print(f"Consumed {item}")
        queue.task_done()

async def main():
    queue=asyncio.Queue(maxsize=2)
    await asyncio.gather(producer(queue),consumer(queue))
    await queue.join()

if __name__ == "__main__":
    asyncio.run(main())
