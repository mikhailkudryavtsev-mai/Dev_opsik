from pathlib import PureWindowsPath

ROOT = PureWindowsPath(r"C:\work\frame")


def portable_name(raw):
    path = PureWindowsPath(raw)
    try:
        relative = path.relative_to(ROOT)
    except ValueError:
        raise ValueError(f"путь вне корня: {raw}") from None
    if not relative.parts or ".." in relative.parts:
        raise ValueError(f"недопустимый путь: {raw}")
    return relative.as_posix()


if __name__ == "__main__":
    assert portable_name(r"C:\work\frame\day 1\entry.cut") == "day 1/entry.cut"
    assert portable_name(r"c:\WORK\Frame\Day 1\Entry.CUT") == "Day 1/Entry.CUT"
    cases = [
        r"D:\other\a.txt",
        r"D:\work\frame\a.txt",
        r"C:\work\frame_old\a.txt",
        r"C:\work\frame",
        "C:\\work\\frame\\",
        r"C:\work\frame\..\other\a.txt",
        r"C:\work\frame\day\..\..\a.txt",
        r"C:\work\other\a.txt",
        r"C:\a.txt",
    ]
    for raw in cases:
        try:
            portable_name(raw)
        except ValueError:
            pass
        else:
            raise AssertionError(raw)
    assert portable_name("C:/work/frame/a/b.cut") == "a/b.cut"
