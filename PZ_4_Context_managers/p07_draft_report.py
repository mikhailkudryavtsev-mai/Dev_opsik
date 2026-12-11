import os
import tempfile
from contextlib import contextmanager
from pathlib import Path
from tempfile import TemporaryDirectory


@contextmanager
def draft_report(path):
    path = Path(path)
    with TemporaryDirectory(dir=path.parent) as folder:
        draft = Path(folder) / path.name
        with open(draft, "w", encoding="utf-8") as file:
            yield file
        os.replace(draft, path)


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        report = Path(folder) / "report.txt"

        with draft_report(report) as file:
            file.write("Все драконы посчитаны.\n")
            draft_path = Path(file.name)
        assert report.read_text(encoding="utf-8") == "Все драконы посчитаны.\n"
        assert file.closed
        assert not draft_path.parent.exists()

        report.write_text("Старая версия\n", encoding="utf-8")
        try:
            with draft_report(str(report)) as file:
                file.write("Только начало...")
                draft_path = Path(file.name)
                raise ValueError("писарь ушёл на обед")
        except ValueError:
            pass
        else:
            raise AssertionError
        assert report.read_text(encoding="utf-8") == "Старая версия\n"
        assert file.closed
        assert not draft_path.parent.exists()

        with draft_report(report) as file:
            draft_path = Path(file.name)
        assert report.read_text(encoding="utf-8") == ""
        assert not draft_path.parent.exists()

        missing = Path(folder) / "none.txt"
        try:
            with draft_report(missing) as file:
                file.write("x")
                raise ValueError
        except ValueError:
            pass
        assert not missing.exists()
        assert sorted(p.name for p in Path(folder).iterdir()) == ["report.txt"]
