import asyncio

async def brew_coffee():
    print("Brewing Coffee....")
    await asyncio.sleep(2)
    print("Coffe is ready")

asyncio.run(brew_coffee())


async def brew(name):
    print(f"Brewing {name}...")
    await asyncio.sleep(2)
    print(f"{name} is ready...")

async def main():
    await asyncio.gather(
        brew("Masala Chai"),
        brew("Ginger CHai"),
        brew("Elachi Chai")
    )

asyncio.run(main())