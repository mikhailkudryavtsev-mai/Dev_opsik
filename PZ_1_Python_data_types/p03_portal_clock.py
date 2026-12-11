def portal_clock(seconds: int) -> tuple[int, int, int, int]:
    day, rest = divmod(seconds, 86400)
    hour, rest = divmod(rest, 3600)
    minute, second = divmod(rest, 60)
    return day, hour, minute, second


if __name__ == "__main__":
    assert portal_clock(90061) == (1, 1, 1, 1)
    assert portal_clock(-1) == (-1, 23, 59, 59)
    assert portal_clock(0) == (0, 0, 0, 0)
    assert portal_clock(-86400) == (-1, 0, 0, 0)
    for value in (10**100, -(10**100)):
        day, hour, minute, second = portal_clock(value)
        assert 0 <= hour <= 23
        assert 0 <= minute <= 59
        assert 0 <= second <= 59
        assert day * 86400 + hour * 3600 + minute * 60 + second == value
