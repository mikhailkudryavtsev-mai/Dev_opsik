def room_loot(items):
    count = 0
    for item in items:
        count += 1
        yield item
    return count


def raid(rooms):
    total = 0
    for room in rooms:
        total += yield from room_loot(room)
    yield f"Итого: {total}"


if __name__ == "__main__":
    rooms = iter([iter(["меч", "утка"]), iter([]), iter(["щит"])])
    assert list(raid(rooms)) == ["меч", "утка", "щит", "Итого: 3"]
    assert list(raid([])) == ["Итого: 0"]
    assert list(room_loot(["утка"])) == ["утка"]
    assert list(raid([iter([])])) == ["Итого: 0"]
    assert list(raid([[], [], []])) == ["Итого: 0"]
    assert list(raid([["a", "a"], ["a"]])) == ["a", "a", "a", "Итого: 3"]
    assert list(raid(r for r in [iter(["x"]), iter(["y"])])) == ["x", "y", "Итого: 2"]

    gen = room_loot(["a", "b"])
    try:
        while True:
            next(gen)
    except StopIteration as stop:
        assert stop.value == 2
