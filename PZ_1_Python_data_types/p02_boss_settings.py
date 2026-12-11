DEFAULTS = {"hp": 100, "nickname": "Гоблин", "friendly_fire": True}


def boss_settings(config: dict) -> dict:
    result = {}
    for key, default in DEFAULTS.items():
        value = config.get(key)
        result[key] = default if value is None else value
    return result


if __name__ == "__main__":
    assert boss_settings({"hp": 0, "nickname": "", "friendly_fire": False}) == {
        "hp": 0,
        "nickname": "",
        "friendly_fire": False,
    }
    assert boss_settings({"hp": None, "debug": 42}) == {
        "hp": 100,
        "nickname": "Гоблин",
        "friendly_fire": True,
    }
    assert boss_settings({}) == DEFAULTS
    assert boss_settings({"hp": None, "nickname": None, "friendly_fire": None}) == DEFAULTS
    source = {"hp": 5}
    boss_settings(source)
    assert source == {"hp": 5}
