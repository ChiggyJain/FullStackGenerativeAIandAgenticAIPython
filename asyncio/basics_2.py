
import asyncio

async def brew_chai(chaiName):
    print(f"Preparing {chaiName} chai!")
    await asyncio.sleep(3)
    print(f"Finished {chaiName} chai!")

async def main():
    await asyncio.gather(
        brew_chai('Masala'),
        brew_chai("Ginger"),
        brew_chai("Lemon")
    )
asyncio.run(main())
print("Complete all chai!")