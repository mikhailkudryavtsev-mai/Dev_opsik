import asyncio


async def probe(name, delay, mode):
    await asyncio.sleep(delay)
    if mode == "error":
        raise ConnectionError(name)
    return "pong"


async def check_one(service, timeout=0.2):
    name, delay, mode = service
    try:
        async with asyncio.timeout(timeout):
            await probe(name, delay, mode)
    except TimeoutError:
        return name, "TIMEOUT"
    except ConnectionError:
        return name, "ERROR"
    return name, "OK"


async def audit(services, timeout=0.2):
    results = await asyncio.gather(*(check_one(service, timeout) for service in services))
    return list(results)


async def main():
    services = [("сайт", 0.05, "ok"), ("оракул", 1.00, "ok"), ("почта", 0.03, "error")]
    assert await audit(services, timeout=0.2) == [
        ("сайт", "OK"),
        ("оракул", "TIMEOUT"),
        ("почта", "ERROR"),
    ]
    assert await audit([], timeout=0.2) == []

    fast = [("a", 0.01, "ok"), ("b", 0.02, "ok")]
    assert await audit(fast, timeout=0.3) == [("a", "OK"), ("b", "OK")]
    slow = [("a", 0.6, "ok"), ("b", 0.7, "ok")]
    assert await audit(slow, timeout=0.1) == [("a", "TIMEOUT"), ("b", "TIMEOUT")]
    broken = [("a", 0.01, "error"), ("b", 0.02, "error")]
    assert await audit(broken, timeout=0.3) == [("a", "ERROR"), ("b", "ERROR")]

    task = asyncio.create_task(check_one(("x", 5, "ok"), timeout=10))
    await asyncio.sleep(0.05)
    task.cancel()
    try:
        await task
    except asyncio.CancelledError:
        pass
    else:
        raise AssertionError
    assert task.cancelled()


if __name__ == "__main__":
    asyncio.run(main())
