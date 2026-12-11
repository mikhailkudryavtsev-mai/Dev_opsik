import builtins
import os
import tempfile
from contextlib import ExitStack
from unittest import mock


def merge_scrolls(paths, destination):
    with ExitStack() as stack:
        sources = [stack.enter_context(open(path, encoding="utf-8")) for path in paths]
        target = stack.enter_context(open(destination, "w", encoding="utf-8"))
        for source in sources:
            target.write(source.read())


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        def p(name):
            return os.path.join(folder, name)

        def write(name, text):
            with open(p(name), "w", encoding="utf-8") as file:
                file.write(text)

        def read(name):
            with open(p(name), encoding="utf-8") as file:
                return file.read()

        write("a.txt", "Меч +1\n")
        write("b.txt", "Печенье +2\n")
        write("all.txt", "Вчерашняя сводка\n")
        merge_scrolls([p("a.txt"), p("b.txt")], p("all.txt"))
        assert read("all.txt") == "Меч +1\nПеченье +2\n"

        merge_scrolls([], p("all.txt"))
        assert read("all.txt") == ""

        write("empty.txt", "")
        write("tail.txt", "без перевода")
        merge_scrolls([p("empty.txt"), p("tail.txt"), p("a.txt")], p("all.txt"))
        assert read("all.txt") == "без переводаМеч +1\n"

        write("all.txt", "Вчерашняя сводка\n")
        opened = []
        real_open = builtins.open

        def spy(*args, **kwargs):
            file = real_open(*args, **kwargs)
            opened.append(file)
            return file

        with mock.patch("builtins.open", spy):
            try:
                merge_scrolls([p("a.txt"), p("missing.txt")], p("all.txt"))
            except FileNotFoundError:
                pass
            else:
                raise AssertionError
        assert opened and all(file.closed for file in opened)
        assert read("all.txt") == "Вчерашняя сводка\n"

        opened.clear()
        with mock.patch("builtins.open", spy):
            merge_scrolls([p("a.txt"), p("b.txt")], p("all.txt"))
        assert len(opened) == 3 and all(file.closed for file in opened)
