# Topic: Asyncio Gather and Tasks

import asyncio
async def fetch(n):
    await asyncio.sleep(0.01)
    return n * 10
async def main():
    res = await asyncio.gather(fetch(1), fetch(2), fetch(3))
    print(res)

asyncio.run(main())

# Logic:
# asyncio.gather schedules multiple coroutines concurrently and returns their results in order.
