import os
import tempfile
from contextlib import closing


def broken_rows(path):
    with open(path, encoding="utf-8") as source:
        return (line.strip() for line in source)


def clean_lines(path):
    with open(path, encoding="utf-8") as source:
        for line in source:
            line = line.strip()
            if line:
                yield line


def first_line(path):
    with closing(clean_lines(path)) as lines:
        return next(lines, None)


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        clues = os.path.join(folder, "clues.txt")
        with open(clues, "w", encoding="utf-8") as file:
            file.write(" утка \n\nследов нет\n")
        try:
            list(broken_rows(clues))
        except ValueError as error:
            print(error)
        assert list(clean_lines(clues)) == ["утка", "следов нет"]
        assert first_line(clues) == "утка"

        empty = os.path.join(folder, "empty.txt")
        open(empty, "w", encoding="utf-8").close()
        assert first_line(empty) is None

        blank = os.path.join(folder, "blank.txt")
        with open(blank, "w", encoding="utf-8") as file:
            file.write("  \n\n \t\n")
        assert list(clean_lines(blank)) == []
        assert first_line(blank) is None

        tail = os.path.join(folder, "tail.txt")
        with open(tail, "w", encoding="utf-8") as file:
            file.write("a\nb")
        assert list(clean_lines(tail)) == ["a", "b"]

        lazy = clean_lines(os.path.join(folder, "missing.txt"))
        try:
            next(lazy)
        except FileNotFoundError:
            pass
        else:
            raise AssertionError
