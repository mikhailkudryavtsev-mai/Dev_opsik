class LabDoor:
    def __init__(self, name, log):
        self.name = name
        self.log = log
        self.is_open = False

    def __enter__(self):
        if self.is_open:
            raise RuntimeError(f"дверь {self.name} уже открыта")
        self.is_open = True
        self.log.append(f"open:{self.name}")
        return self

    def __exit__(self, exc_type, exc, traceback):
        self.is_open = False
        self.log.append(f"close:{self.name}")
        return False


if __name__ == "__main__":
    log = []
    with LabDoor("A", log) as door:
        assert door.is_open
    assert not door.is_open
    assert log == ["open:A", "close:A"]

    log = []
    a, b = LabDoor("A", log), LabDoor("B", log)
    assert not a.is_open and not b.is_open
    try:
        with a:
            with b:
                raise ValueError("печенье")
    except ValueError:
        pass
    else:
        raise AssertionError
    assert log == ["open:A", "open:B", "close:B", "close:A"]
    assert not a.is_open and not b.is_open

    log = []
    door = LabDoor("A", log)
    with door:
        pass
    with door:
        pass
    assert log == ["open:A", "close:A", "open:A", "close:A"]

    log = []
    door = LabDoor("A", log)
    try:
        with door:
            with door:
                pass
    except RuntimeError:
        pass
    else:
        raise AssertionError
    assert log == ["open:A", "close:A"]
    assert not door.is_open
