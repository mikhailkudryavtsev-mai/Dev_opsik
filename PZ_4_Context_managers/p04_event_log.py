import io
import os
import tempfile
from contextlib import nullcontext
from pathlib import Path


def event_log(target):
    if isinstance(target, (str, Path)):
        return open(target, "a", encoding="utf-8")
    return nullcontext(target)


def write_event(target, message):
    with event_log(target) as stream:
        stream.write(message + "\n")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        path = os.path.join(folder, "events.txt")
        with open(path, "w", encoding="utf-8") as file:
            file.write("Старт\n")
        write_event(path, "Финиш")
        with open(path, encoding="utf-8") as file:
            assert file.read() == "Старт\nФиниш\n"

        fresh = Path(folder) / "new.txt"
        write_event(fresh, "раз")
        write_event(fresh, "два")
        assert fresh.read_text(encoding="utf-8") == "раз\nдва\n"

        buffer = io.StringIO()
        write_event(buffer, "Кот вошёл в чат")
        assert not buffer.closed
        assert buffer.getvalue() == "Кот вошёл в чат\n"

        with event_log(buffer) as stream:
            assert stream is buffer
        assert not buffer.closed

        middle = io.StringIO("0123456789")
        middle.seek(4)
        write_event(middle, "X")
        assert middle.getvalue() == "0123X\n6789"

        try:
            with event_log(path) as stream:
                raise ValueError
        except ValueError:
            pass
        assert stream.closed

        try:
            with event_log(buffer) as stream:
                raise ValueError
        except ValueError:
            pass
        assert not buffer.closed
