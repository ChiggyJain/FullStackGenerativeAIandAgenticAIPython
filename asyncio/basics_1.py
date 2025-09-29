
import asyncio

async def brew_chai():
    print("Preparing chai!")
    await asyncio.sleep(3)
    print("Finished chai!")

print("Before calling async func brew_chai()")
asyncio.run(brew_chai())
print("After calling async func brew_chai()")