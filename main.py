import asyncio

async def timer(name, delay):
    for i in range(3):
        await asyncio.sleep(delay)
        print(f"{name} tick {i+1}")

async def main():
    task1 = asyncio.create_task(timer("Timer1", 1))
    task2 = asyncio.create_task(timer("Timer2", 0.7))
    await asyncio.gather(task1, task2)

asyncio.run(main())
