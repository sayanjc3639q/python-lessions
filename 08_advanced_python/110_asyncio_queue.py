# Topic: Asyncio Queue Producer Consumer

import asyncio
async def main():
    q = asyncio.Queue()
    await q.put("job1")
    await q.put("job2")
    print(await q.get(), await q.get())

asyncio.run(main())

# Logic:
# asyncio.Queue coordinates async producers and consumers safely inside a single event loop.
