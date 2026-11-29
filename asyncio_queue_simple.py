import asyncio


async def producer(queue):

    for i in range(1, 6):

        # Add a job to the queue.
        await queue.put(i)

        print(f"Produced: {i}")

async def consumer(queue):

    for _ in range(5):

        # Retrieve a job from the queue.
        item = await queue.get()

        # Simulate processing.
        await asyncio.sleep(1)

        print(f"Consumed: {item}")

        # Mark the job as completed.
        queue.task_done()

async def main():

    queue = asyncio.Queue(maxsize=2)

    # Run producer and consumer concurrently.
    await asyncio.gather(
        producer(queue),
        consumer(queue)
    )

if __name__ == "__main__":
    asyncio.run(main())