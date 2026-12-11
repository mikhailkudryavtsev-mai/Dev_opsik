class DungeonIterator:
    def __init__(self, rooms):
        self._rooms = rooms
        self._index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self._index >= len(self._rooms):
            raise StopIteration
        room = self._rooms[self._index]
        self._index += 1
        return room


class Dungeon:
    def __init__(self, rooms):
        self._rooms = tuple(rooms)

    def __iter__(self):
        return DungeonIterator(self._rooms)


if __name__ == "__main__":
    dungeon = Dungeon(["скелет", "сундук", "выход"])
    a, b = iter(dungeon), iter(dungeon)
    assert next(a) == "скелет"
    assert next(a) == "сундук"
    assert next(b) == "скелет"
    assert list(a) == ["выход"]
    assert list(b) == ["сундук", "выход"]
    assert iter(a) is a
    assert list(dungeon) == ["скелет", "сундук", "выход"]
    assert list(Dungeon([])) == []
    source = ["a"]
    d = Dungeon(source)
    source.append("b")
    assert list(d) == ["a"]
    done = iter(d)
    list(done)
    for _ in range(2):
        try:
            next(done)
        except StopIteration:
            pass
        else:
            raise AssertionError
