def typed_counts(values) -> dict:
    counts = {}
    for value in values:
        key = (type(value), value)
        counts[key] = counts.get(key, 0) + 1
    return counts


if __name__ == "__main__":
    passports = {True: "утка", 1: "гусь", 1.0: "дракон"}
    print(len(passports))
    print(passports[True])

    result = typed_counts([True, 1, 1.0, "1", False, 0, True])
    assert len(result) == 6
    assert result[(bool, True)] == 2
    assert result[(int, 1)] == 1
    assert result[(float, 1.0)] == 1
    assert result[(str, "1")] == 1
    assert result[(bool, False)] == 1
    assert result[(int, 0)] == 1
    assert typed_counts([]) == {}
    assert typed_counts(["a", "a"]) == {(str, "a"): 2}
    assert typed_counts([0.0, -0.0]) == {(float, 0.0): 2}
