import asyncio


async def teleport_all(passengers, limit=3):
    if limit < 1:
        raise ValueError("limit должен быть не меньше 1")
    semaphore = asyncio.Semaphore(limit)
    active = 0
    peak = 0

    async def cross(name):
        nonlocal active, peak
        async with semaphore:
            active += 1
            peak = max(peak, active)
            try:
                await asyncio.sleep(0.1)
            finally:
                active -= 1
        return name

    tasks = [asyncio.create_task(cross(name)) for name in passengers]
    arrived = [await task for task in tasks]
    return arrived, peak


async def main():
    passengers = ["Гоблин-" + str(i) for i in range(1, 9)]

    arrived, peak = await teleport_all(passengers, limit=3)
    assert arrived == passengers
    assert 1 < peak <= 3

    arrived, peak = await teleport_all(passengers, limit=1)
    assert arrived == passengers
    assert peak == 1

    assert await teleport_all(["Шаман"], limit=1) == (["Шаман"], 1)
    assert await teleport_all([], limit=3) == ([], 0)

    arrived, peak = await teleport_all(passengers, limit=100)
    assert peak == len(passengers)

    arrived, peak = await teleport_all(["Гоблин", "Гоблин", "Гоблин"], limit=2)
    assert arrived == ["Гоблин", "Гоблин", "Гоблин"]
    assert peak == 2

    first = await teleport_all(["a", "b"], limit=2)
    second = await teleport_all(["a", "b"], limit=2)
    assert first == second == (["a", "b"], 2)

    try:
        await teleport_all(["a"], limit=0)
    except ValueError:
        pass
    else:
        raise AssertionError


if __name__ == "__main__":
    asyncio.run(main())
