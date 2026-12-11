from collections.abc import Iterable


def energy_report(values: Iterable[int]) -> tuple[int, int, float | None]:
    count = 0
    total = 0
    for value in values:
        count += 1
        total += value
    if count == 0:
        return 0, 0, None
    return count, total, total / count


if __name__ == "__main__":
    values = iter([3, -1, 4])
    total = sum(values)
    print(len(list(values)))

    stream = iter([3, -1, 4])
    assert energy_report(stream) == (3, 6, 2.0)
    assert list(stream) == []
    assert energy_report(iter([])) == (0, 0, None)
    assert energy_report(x for x in [0, 0]) == (2, 0, 0.0)
    assert energy_report([7]) == (1, 7, 7.0)
    assert energy_report([-3, -4]) == (2, -7, -3.5)

    class OnePass:
        def __init__(self):
            self.used = False

        def __iter__(self):
            if self.used:
                raise RuntimeError
            self.used = True
            return iter([1, 2, 3])

    assert energy_report(OnePass()) == (3, 6, 2.0)
