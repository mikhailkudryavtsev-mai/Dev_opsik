from itertools import count, islice


def batches(items, size):
    if size < 1:
        raise ValueError("size должен быть положительным")
    iterator = iter(items)
    while True:
        batch = tuple(islice(iterator, size))
        if not batch:
            return
        yield batch


if __name__ == "__main__":
    assert list(batches(iter([1, 2, 3, 4, 5]), 2)) == [(1, 2), (3, 4), (5,)]
    assert list(batches([None, 0, None], 2)) == [(None, 0), (None,)]
    source = iter([10, 20, 30])
    assert next(batches(source, 2)) == (10, 20)
    assert next(source) == 30
    assert list(batches([], 3)) == []
    assert list(batches([1, 2], 1)) == [(1,), (2,)]
    assert list(batches([1, 2, 3, 4], 2)) == [(1, 2), (3, 4)]
    assert list(islice(batches(count(), 3), 2)) == [(0, 1, 2), (3, 4, 5)]
    bad = batches([1], 0)
    try:
        next(bad)
    except ValueError:
        pass
    else:
        raise AssertionError
