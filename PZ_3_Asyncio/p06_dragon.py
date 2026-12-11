import asyncio
import time


def stamp_report():
    time.sleep(0.6)
    return "справка: дракон жив"


async def pulse():
    for number in range(6):
        print("пульс", number)
        await asyncio.sleep(0.1)


async def main_blocking():
    start = time.perf_counter()
    task = asyncio.create_task(pulse())
    report = stamp_report()
    await task
    print(report)
    return time.perf_counter() - start


async def main_threaded():
    start = time.perf_counter()
    task = asyncio.create_task(pulse())
    report = await asyncio.to_thread(stamp_report)
    print(report)
    await task
    return time.perf_counter() - start


if __name__ == "__main__":
    print("старый вариант")
    old = asyncio.run(main_blocking())
    print(f"время: {old:.2f} с")
    print("исправленный вариант")
    new = asyncio.run(main_threaded())
    print(f"время: {new:.2f} с")
    assert new < old
