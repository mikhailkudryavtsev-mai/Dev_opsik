from itertools import groupby


def mood_runs(moods):
    for mood, group in groupby(moods):
        yield mood, sum(1 for _ in group)


if __name__ == "__main__":
    moods = iter(["спит", "спит", "орёт", "ест", "ест", "спит"])
    assert list(mood_runs(moods)) == [("спит", 2), ("орёт", 1), ("ест", 2), ("спит", 1)]
    assert list(mood_runs(["ест", "ест", "ест"])) == [("ест", 3)]
    assert list(mood_runs([])) == []
    assert list(mood_runs(["ест"])) == [("ест", 1)]
    assert list(mood_runs(["a", "b", "a", "b"])) == [("a", 1), ("b", 1), ("a", 1), ("b", 1)]
    assert list(mood_runs(["", "", "x"])) == [("", 2), ("x", 1)]
