from contextlib import contextmanager

_MISSING = object()


@contextmanager
def temporary_settings(settings, **changes):
    saved = {key: settings.get(key, _MISSING) for key in changes}
    settings.update(changes)
    try:
        yield settings
    finally:
        for key, value in saved.items():
            if value is _MISSING:
                settings.pop(key, None)
            else:
                settings[key] = value


if __name__ == "__main__":
    settings = {"sound": 70, "mode": "normal"}
    with temporary_settings(settings, sound=0, invisible=True) as active:
        assert active is settings
        assert settings["sound"] == 0
        assert settings["invisible"] is True
        settings["coins"] = 10
    assert settings == {"sound": 70, "mode": "normal", "coins": 10}

    settings = {"sound": 70}
    with temporary_settings(settings, sound=0):
        assert settings["sound"] == 0
        with temporary_settings(settings, sound=10):
            assert settings["sound"] == 10
            with temporary_settings(settings, sound=0):
                assert settings["sound"] == 0
            assert settings["sound"] == 10
        assert settings["sound"] == 0
    assert settings["sound"] == 70

    settings = {"sound": 70}
    try:
        with temporary_settings(settings, sound=1, extra=2):
            raise ValueError
    except ValueError:
        pass
    assert settings == {"sound": 70}

    settings = {"a": 1}
    with temporary_settings(settings) as active:
        assert active is settings
    assert settings == {"a": 1}

    settings = {"a": None}
    with temporary_settings(settings, a=5):
        assert settings["a"] == 5
    assert settings == {"a": None}

    settings = {"a": 1}
    with temporary_settings(settings, a=2, b=3):
        del settings["a"]
    assert settings == {"a": 1}
