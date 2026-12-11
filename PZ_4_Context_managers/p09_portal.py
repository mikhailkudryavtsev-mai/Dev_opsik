import asyncio
from contextlib import asynccontextmanager


@asynccontextmanager
async def portal(log):
    await asyncio.sleep(0)
    gate = {"open": True}
    log.append("open")
    try:
        yield gate
    finally:
        await asyncio.sleep(0)
        gate["open"] = False
        log.append("close")


async def visitor(log, ready):
    async with portal(log) as gate:
        assert gate["open"]
        log.append("work")
        ready.set()
        await asyncio.Event().wait()


async def main():
    log = []
    async with portal(log) as gate:
        log.append("work")
    assert log == ["open", "work", "close"]
    assert gate["open"] is False

    log = []
    try:
        async with portal(log) as gate:
            log.append("work")
            raise ValueError
    except ValueError:
        pass
    else:
        raise AssertionError
    assert log == ["open", "work", "close"]
    assert gate["open"] is False

    log = []
    ready = asyncio.Event()
    task = asyncio.create_task(visitor(log, ready))
    await ready.wait()
    task.cancel()
    try:
        await task
    except asyncio.CancelledError:
        pass
    else:
        raise AssertionError
    assert log == ["open", "work", "close"]
    assert task.cancelled()

    log_a, log_b = [], []
    ready_a, ready_b = asyncio.Event(), asyncio.Event()
    task_a = asyncio.create_task(visitor(log_a, ready_a))
    task_b = asyncio.create_task(visitor(log_b, ready_b))
    await ready_a.wait()
    await ready_b.wait()
    task_a.cancel()
    try:
        await task_a
    except asyncio.CancelledError:
        pass
    assert log_a == ["open", "work", "close"]
    assert log_b == ["open", "work"]
    task_b.cancel()
    try:
        await task_b
    except asyncio.CancelledError:
        pass
    assert log_b == ["open", "work", "close"]


if __name__ == "__main__":
    asyncio.run(main())
