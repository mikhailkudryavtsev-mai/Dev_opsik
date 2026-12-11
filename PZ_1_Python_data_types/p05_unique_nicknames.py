import unicodedata


def unique_nicknames(names: list[str]) -> list[str]:
    seen = set()
    result = []
    for name in names:
        normalized = unicodedata.normalize("NFC", name.strip().casefold())
        if normalized and normalized not in seen:
            seen.add(normalized)
            result.append(normalized)
    return result


if __name__ == "__main__":
    names = [" УТКА ", "утка", "И\u0306ожик", "ЙОЖИК", " "]
    assert unique_nicknames(names) == ["утка", "йожик"]
    assert unique_nicknames(["Straße", "STRASSE"]) == ["strasse"]
    assert unique_nicknames([]) == []
    assert unique_nicknames(["  ", "\t"]) == []
    assert unique_nicknames(["\u00e9", "e\u0301"]) == ["\u00e9"]
    assert unique_nicknames(["a", "\u0430"]) == ["a", "\u0430"]
