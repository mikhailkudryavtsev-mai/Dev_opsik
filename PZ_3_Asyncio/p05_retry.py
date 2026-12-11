import asyncio

scenarios = {
    "сундук": ["temporary", "temporary", "ok"],
    "замок": ["forbidden"],
    "мост": ["temporary", "temporary", "temporary"],
    "лёгкий": ["ok"],
}


async def request(name, attempt):
    await asyncio.sleep(0.03)
    answers = scenarios[name]
    answer = answers[min(attempt, len(answers)) - 1]
    if answer == "ok":
        return "добыча: " + name
    if answer == "temporary":
        raise ConnectionError(name)
    raise PermissionError(name)


async def retry(name, attempts=3, base_delay=0.05, journal=None):
    if attempts < 1:
        raise ValueError("attempts должен быть не меньше 1")
    if journal is None:
        journal = []
    for attempt in range(1, attempts + 1):
        journal.append(attempt)
        try:
            return await request(name, attempt)
        except ConnectionError:
            if attempt == attempts:
                raise
            await asyncio.sleep(base_delay * 2 ** (attempt - 1))


async def main():
    journal = []
    assert await retry("сундук", journal=journal) == "добыча: сундук"
    assert journal == [1, 2, 3]

    journal = []
    try:
        await retry("замок", journal=journal)
    except PermissionError:
        pass
    else:
        raise AssertionError
    assert journal == [1]

    journal = []
    try:
        await retry("мост", journal=journal)
    except ConnectionError:
        pass
    else:
        raise AssertionError
    assert journal == [1, 2, 3]

    journal = []
    assert await retry("лёгкий", journal=journal) == "добыча: лёгкий"
    assert journal == [1]

    journal = []
    try:
        await retry("мост", attempts=1, journal=journal)
    except ConnectionError:
        pass
    assert journal == [1]

    journal = []
    try:
        await retry("мост", attempts=0, journal=journal)
    except ValueError:
        pass
    else:
        raise AssertionError
    assert journal == []

    journal = []
    task = asyncio.create_task(retry("мост", base_delay=0.5, journal=journal))
    await asyncio.sleep(0.1)
    task.cancel()
    try:
        await task
    except asyncio.CancelledError:
        pass
    else:
        raise AssertionError
    await asyncio.sleep(0.2)
    assert journal == [1]


if __name__ == "__main__":
    asyncio.run(main())
