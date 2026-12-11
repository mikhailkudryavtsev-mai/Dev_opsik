import asyncio


async def scout(name, delay, gold, finished):
    await asyncio.sleep(delay)
    finished.append(name)
    return name, gold


async def collect_report(routes):
    finished = []
    results = await asyncio.gather(
        *(scout(name, delay, gold, finished) for name, delay, gold in routes)
    )
    return list(results), finished


async def main():
    routes = [("Борис", 0.30, 40), ("Кот", 0.05, 7), ("Зоя", 0.15, 25)]
    report, finished = await collect_report(routes)
    assert report == [("Борис", 40), ("Кот", 7), ("Зоя", 25)]
    assert finished == ["Кот", "Зоя", "Борис"]
    assert sorted(finished) == ["Борис", "Зоя", "Кот"]
    assert await collect_report([]) == ([], [])

    report, finished = await collect_report([("Иван", 0.05, 1), ("Иван", 0.05, 2)])
    assert report == [("Иван", 1), ("Иван", 2)]
    assert finished == ["Иван", "Иван"]

    report, finished = await collect_report([("a", 0.1, 1), ("b", 0.1, 2), ("c", 0.1, 3)])
    assert report == [("a", 1), ("b", 2), ("c", 3)]
    assert sorted(finished) == ["a", "b", "c"]

    experiment = []
    task = asyncio.create_task(scout("Лис", 0.05, 5, experiment))
    first = await task
    second = await task
    assert first == second == ("Лис", 5)
    assert experiment == ["Лис"]

    coroutine = scout("Ёж", 0, 1, [])
    await coroutine
    try:
        await coroutine
    except RuntimeError as error:
        print(error)


if __name__ == "__main__":
    asyncio.run(main())
