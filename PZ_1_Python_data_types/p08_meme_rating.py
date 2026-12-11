def meme_rating(votes: list[str]) -> list[tuple[str, int]]:
    counts = {}
    for vote in votes:
        counts[vote] = counts.get(vote, 0) + 1
    return sorted(counts.items(), key=lambda item: item[1], reverse=True)


if __name__ == "__main__":
    assert meme_rating(["утка", "кот", "утка", "гусь", "кот"]) == [
        ("утка", 2),
        ("кот", 2),
        ("гусь", 1),
    ]
    assert meme_rating(["z", "a"]) == [("z", 1), ("a", 1)]
    assert meme_rating([]) == []
    assert meme_rating(["a", "a", "a"]) == [("a", 3)]
    assert meme_rating(["a", "A"]) == [("a", 1), ("A", 1)]
