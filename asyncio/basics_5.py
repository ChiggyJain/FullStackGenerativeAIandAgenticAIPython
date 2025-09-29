import asyncio
import time
from concurrent.futures import ProcessPoolExecutor
from concurrent.futures.thread import ThreadPoolExecutor

### moving sync-task into separate process via multiprocessing-concept

def checkStock(itemName):
    print(f"Checking item {itemName} stock!")
    time.sleep(3)
    return f"{itemName} stock 42"

async def main():
    loop = asyncio.get_running_loop()
    with ProcessPoolExecutor() as pool:
        result = await loop.run_in_executor(pool, checkStock, "Ginger")
        print(result)

asyncio.run(main())