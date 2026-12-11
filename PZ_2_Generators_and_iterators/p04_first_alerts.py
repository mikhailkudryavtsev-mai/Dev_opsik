def parse_alert(line):
    parts = line.split()
    if len(parts) != 2 or parts[0] != "ALERT":
        return None
    try:
        value = int(parts[1])
    except ValueError:
        return None
    if value < 0:
        return None
    return value


def first_alerts(lines, limit):
    if limit < 0:
        raise ValueError("лимит не может быть отрицательным")
    if limit == 0:
        return
    found = 0
    for line in lines:
        value = parse_alert(line)
        if value is not None and value >= 100:
            yield value
            found += 1
            if found >= limit:
                return


if __name__ == "__main__":
    source = iter([
        "INFO 999", "ALERT ???", "ALERT 80",
        "ALERT 140", "ALERT 210", "ALERT 999",
    ])
    assert list(first_alerts(source, 2)) == [140, 210]
    assert next(source) == "ALERT 999"
    assert parse_alert("ALERT 0") == 0
    assert parse_alert("ALERT -5") is None
    assert parse_alert("ALERT 1 2") is None
    assert parse_alert("ALERT    150") == 150
    assert list(first_alerts([], 3)) == []
    assert list(first_alerts(["ALERT 1"], 3)) == []
    zero = iter(["ALERT 500"])
    assert list(first_alerts(zero, 0)) == []
    assert next(zero) == "ALERT 500"
    assert list(first_alerts(["ALERT 100", "ALERT 200"], 5)) == [100, 200]
    negative = first_alerts([], -1)
    try:
        next(negative)
    except ValueError:
        pass
    else:
        raise AssertionError
