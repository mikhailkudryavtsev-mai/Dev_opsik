def raid_audit(alpha: set[str], beta: set[str], required: set[str]):
    both = frozenset(alpha & beta)
    exactly_one = frozenset(alpha ^ beta)
    missing = frozenset(required - (alpha | beta))
    return both, exactly_one, missing


if __name__ == "__main__":
    result = raid_audit(
        {"танк", "маг"},
        {"маг", "лекарь"},
        {"танк", "лекарь", "бард"},
    )
    assert result == (
        frozenset({"маг"}),
        frozenset({"танк", "лекарь"}),
        frozenset({"бард"}),
    )
    cache = {result: "состав проверен"}
    assert cache[result] == "состав проверен"
    assert raid_audit(set(), set(), set()) == (frozenset(), frozenset(), frozenset())
    team = {"маг"}
    assert raid_audit(team, set(team), {"маг"}) == (
        frozenset({"маг"}),
        frozenset(),
        frozenset(),
    )
    assert team == {"маг"}
