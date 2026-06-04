"""Build an async function with asyncio for parallel API calls."""

import asyncio
async def api_call_1():
    print("Fetching data from API 1...")
    await asyncio.sleep(2)
    print("API 1 response received")

async def api_call_2():
    print("Fetching data from API 2...")
    await asyncio.sleep(3)
    print("API 2 response received")

async def main():
    await asyncio.gather(
        api_call_1(),
        api_call_2()
    )

asyncio.run(main())

