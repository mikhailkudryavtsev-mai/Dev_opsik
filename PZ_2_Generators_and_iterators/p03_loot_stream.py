from itertools import islice


def loot_stream(items):
    if not items:
        raise ValueError("нет предметов")
    number = 0
    while True:
        for item in items:
            number += 1
            yield number, item


if __name__ == "__main__":
    g = loot_stream(("меч", "утка"))
    assert list(islice(g, 5)) == [
        (1, "меч"),
        (2, "утка"),
        (3, "меч"),
        (4, "утка"),
        (5, "меч"),
    ]
    assert next(g) == (6, "утка")
    assert list(islice(loot_stream(("утка",)), 3)) == [(1, "утка"), (2, "утка"), (3, "утка")]
    assert list(islice(loot_stream(("a", "b", "c")), 4)) == [(1, "a"), (2, "b"), (3, "c"), (4, "a")]
    first = loot_stream(("x",))
    second = loot_stream(("x",))
    assert next(first) == (1, "x")
    assert next(first) == (2, "x")
    assert next(second) == (1, "x")
    empty = loot_stream(())
    try:
        next(empty)
    except ValueError:
        pass
    else:
        raise AssertionError
