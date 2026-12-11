import asyncio
import time


async def brew(name, delay):
    print(f"готовлю {name}")
    await asyncio.sleep(delay)
    print(f"{name} готов")
    return name


async def make_order(order, concurrent=False):
    if not concurrent:
        results = []
        for name, delay in order:
            results.append(await brew(name, delay))
        return results
    tasks = [asyncio.create_task(brew(name, delay)) for name, delay in order]
    results = []
    for task in tasks:
        results.append(await task)
    return results


async def main():
    order = [("эспрессо", 0.3), ("чай", 0.2), ("какао", 0.4)]

    start = time.perf_counter()
    sequential = await make_order(order)
    sequential_time = time.perf_counter() - start

    start = time.perf_counter()
    concurrent = await make_order(order, concurrent=True)
    concurrent_time = time.perf_counter() - start

    print(f"по очереди: {sequential_time:.2f} с")
    print(f"одновременно: {concurrent_time:.2f} с")

    names = ["эспрессо", "чай", "какао"]
    assert sequential == names
    assert concurrent == names
    assert concurrent_time < sequential_time
    assert await make_order([], concurrent=True) == []
    assert await make_order([], concurrent=False) == []
    assert await make_order([("чай", 0.1)], concurrent=True) == ["чай"]
    assert await make_order([("чай", 0.0), ("чай", 0.0)], concurrent=True) == ["чай", "чай"]
    assert await make_order([("чай", 0)]) == ["чай"]


if __name__ == "__main__":
    asyncio.run(main())
