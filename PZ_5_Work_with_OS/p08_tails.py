import asyncio
import collections
import sys
import time
from contextlib import suppress


async def tails(jobs, limit, timeout):
    if not isinstance(limit, int) or limit < 1:
        raise ValueError("limit должен быть целым числом не меньше 1")
    if timeout <= 0:
        raise ValueError("timeout должен быть положительным")
    semaphore = asyncio.Semaphore(limit)

    async def run(label, cmd):
        async with semaphore:
            proc = await asyncio.create_subprocess_exec(
                *cmd,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.STDOUT,
            )
            last = collections.deque(maxlen=3)
            try:
                async with asyncio.timeout(timeout):
                    async for raw in proc.stdout:
                        last.append(raw.decode("utf-8", errors="replace").rstrip("\r\n"))
                    code = await proc.wait()
            except TimeoutError:
                return label, None, []
            finally:
                if proc.returncode is None:
                    with suppress(ProcessLookupError):
                        proc.kill()
                    await proc.communicate()
            return label, code, list(last)

    async with asyncio.TaskGroup() as group:
        tasks = [group.create_task(run(label, cmd)) for label, cmd in jobs]
    return [task.result() for task in tasks]


async def main():
    py = [sys.executable, "-c"]

    job = ("frame", py + ["for i in range(4): print(i)"])
    assert await tails([job], 1, 2) == [("frame", 0, ["1", "2", "3"])]

    assert await tails([], 2, 1) == []
    assert await tails([("quiet", py + ["pass"])], 1, 2) == [("quiet", 0, [])]

    err = "import sys; print('a'); print('last', file=sys.stderr)"
    assert await tails([("e", py + [err])], 1, 2) == [("e", 0, ["a", "last"])]

    assert await tails([("bad", py + ["print('x'); raise SystemExit(5)"])], 1, 2) == [("bad", 5, ["x"])]

    jobs = [
        ("slow", py + ["import time; print('start', flush=True); time.sleep(10)"]),
        ("fast", py + ["print('ok')"]),
        ("fast2", py + ["print('ok2')"]),
    ]
    start = time.perf_counter()
    result = await tails(jobs, 2, 0.4)
    assert time.perf_counter() - start < 5
    assert result == [("slow", None, []), ("fast", 0, ["ok"]), ("fast2", 0, ["ok2"])]

    many = [(f"j{i}", py + [f"print({i})"]) for i in range(6)]
    result = await tails(many, 2, 5)
    assert result == [(f"j{i}", 0, [str(i)]) for i in range(6)]

    for bad_limit in (0, -1):
        try:
            await tails([], bad_limit, 1)
        except ValueError:
            pass
        else:
            raise AssertionError
    try:
        await tails([], 1, 0)
    except ValueError:
        pass
    else:
        raise AssertionError

    task = asyncio.create_task(tails([("s", py + ["import time; time.sleep(30)"])], 1, 20))
    await asyncio.sleep(0.5)
    task.cancel()
    try:
        await task
    except asyncio.CancelledError:
        pass
    else:
        raise AssertionError


if __name__ == "__main__":
    asyncio.run(main())
