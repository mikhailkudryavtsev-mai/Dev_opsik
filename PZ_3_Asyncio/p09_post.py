import asyncio

STOP = object()


async def parcels(n):
    for number in range(1, n + 1):
        await asyncio.sleep(0.01)
        yield number


async def deliver(number):
    await asyncio.sleep(0.05)
    if number % 5 == 0:
        raise ValueError("посылка шипит")
    return number


async def dispatch(n, workers=2, capacity=3):
    queue = asyncio.Queue(maxsize=capacity)
    result = {}

    async def worker():
        while True:
            item = await queue.get()
            try:
                if item is STOP:
                    return
                try:
                    await deliver(item)
                except ValueError:
                    result[item] = "ERROR"
                else:
                    result[item] = "OK"
            finally:
                queue.task_done()

    async with asyncio.TaskGroup() as group:
        for _ in range(workers):
            group.create_task(worker())
        async for number in parcels(n):
            await queue.put(number)
        for _ in range(workers):
            await queue.put(STOP)
        await queue.join()
    return dict(sorted(result.items()))


async def main():
    result = await dispatch(12)
    assert len(result) == 12
    assert sorted(k for k, v in result.items() if v == "ERROR") == [5, 10]
    assert list(result.values()).count("OK") == 10
    assert await dispatch(0) == {}
    assert await dispatch(1) == {1: "OK"}
    assert await dispatch(7, workers=2, capacity=1) == {
        1: "OK", 2: "OK", 3: "OK", 4: "OK", 5: "ERROR", 6: "OK", 7: "OK",
    }
    assert await dispatch(2, workers=5, capacity=1) == {1: "OK", 2: "OK"}
    assert await dispatch(0, workers=3) == {}


if __name__ == "__main__":
    asyncio.run(main())
