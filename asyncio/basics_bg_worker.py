import asyncio
import time
import threading

def backgroundWorker():
    while True:
        print("Checking the system health!")
        time.sleep(5)
async def fetchOrder():
    await asyncio.sleep(1)
    print("Order fetched")

#t1 = threading.Thread(target=backgroundWorker, daemon=True).start()
t1 = threading.Thread(target=backgroundWorker, daemon=False).start()
asyncio.run(fetchOrder())
