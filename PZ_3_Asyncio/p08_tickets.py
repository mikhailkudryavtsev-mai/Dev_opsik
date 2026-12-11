import asyncio

tickets = 1


async def buy():
    global tickets
    if tickets == 0:
        return False
    await asyncio.sleep(0)
    tickets -= 1
    return True


class TicketOffice:
    def __init__(self, tickets):
        self.tickets = tickets
        self._lock = asyncio.Lock()

    async def buy(self):
        async with self._lock:
            if self.tickets == 0:
                return False
            await asyncio.sleep(0)
            self.tickets -= 1
            return True


async def main():
    broken = await asyncio.gather(buy(), buy())
    print(broken, tickets)

    office = TicketOffice(5)
    results = await asyncio.gather(*(office.buy() for _ in range(20)))
    assert sum(results) == 5
    assert office.tickets == 0

    empty = TicketOffice(0)
    assert await asyncio.gather(*(empty.buy() for _ in range(3))) == [False, False, False]
    assert empty.tickets == 0

    spare = TicketOffice(10)
    results = await asyncio.gather(*(spare.buy() for _ in range(4)))
    assert sum(results) == 4
    assert spare.tickets == 6

    first, second = TicketOffice(1), TicketOffice(1)
    results = await asyncio.gather(first.buy(), second.buy())
    assert results == [True, True]
    assert first.tickets == second.tickets == 0


if __name__ == "__main__":
    asyncio.run(main())
