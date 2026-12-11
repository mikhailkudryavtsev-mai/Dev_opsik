import asyncio


async def prepare(name, delay, fail, started, cleaned):
    started.append(name)
    try:
        await asyncio.sleep(delay)
        if fail:
            raise RuntimeError(f"{name}: щит оказался картонным")
        return name
    finally:
        cleaned.append(name)


async def run_raid(members, started, cleaned):
    async with asyncio.TaskGroup() as group:
        tasks = [
            group.create_task(prepare(name, delay, fail, started, cleaned))
            for name, delay, fail in members
        ]
    return [task.result() for task in tasks]


async def main():
    members = [("маг", 0.4, False), ("танк", 0.1, True), ("лекарь", 0.6, False)]

    started, cleaned = [], []
    try:
        await run_raid(members, started, cleaned)
    except* RuntimeError as group:
        for error in group.exceptions:
            print(error)
    else:
        raise AssertionError
    assert sorted(cleaned) == sorted(started)
    assert len(cleaned) == len(set(cleaned))
    assert len(started) == 3

    started, cleaned = [], []
    ok_members = [(name, delay, False) for name, delay, _ in members]
    result = await run_raid(ok_members, started, cleaned)
    assert result == ["маг", "танк", "лекарь"]
    assert sorted(cleaned) == sorted(started)

    started, cleaned = [], []
    assert await run_raid([], started, cleaned) == []
    assert started == [] and cleaned == []

    started, cleaned = [], []
    assert await run_raid([("соло", 0.01, False)], started, cleaned) == ["соло"]
    assert started == cleaned == ["соло"]


if __name__ == "__main__":
    asyncio.run(main())
