# Topic: Asyncio Coroutines

import asyncio
async def say_hello():
    await asyncio.sleep(0.01)
    return "Hello Async"

print(asyncio.run(say_hello()))

# Logic:
# async def defines a coroutine; await yields control to the event loop while waiting.
