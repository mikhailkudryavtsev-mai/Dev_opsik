import os
import tempfile
import zipfile


def fail(error):
    raise error


def pack(src, target):
    names = []
    for folder, dirs, files in os.walk(src, onerror=fail):
        dirs[:] = [
            name
            for name in dirs
            if name != "drafts" and not os.path.islink(os.path.join(folder, name))
        ]
        for name in files:
            full = os.path.join(folder, name)
            if os.path.islink(full):
                continue
            if os.path.splitext(name)[1].lower() == ".cut":
                names.append(os.path.relpath(full, src).replace(os.sep, "/"))
    names.sort()
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as archive:
        for name in names:
            archive.write(os.path.join(src, *name.split("/")), arcname=name)
    return names


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as base:
        src = os.path.join(base, "in")
        for name, text in [
            ("a.cut", "AAA"),
            ("day/b.cut", "BBB"),
            ("drafts/old.cut", "OLD"),
            ("day/drafts/old.cut", "OLD"),
            ("notes.txt", "N"),
        ]:
            path = os.path.join(src, *name.split("/"))
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as file:
                file.write(text)
        os.symlink(os.path.join(src, "a.cut"), os.path.join(src, "link.cut"))

        target = os.path.join(base, "result.zip")
        with open(target, "w") as file:
            file.write("старое")
        assert pack(src, target) == ["a.cut", "day/b.cut"]
        with zipfile.ZipFile(target) as archive:
            assert archive.namelist() == ["a.cut", "day/b.cut"]
            assert archive.read("a.cut") == b"AAA"
            assert archive.read("day/b.cut") == b"BBB"

        empty = os.path.join(base, "empty")
        os.mkdir(empty)
        empty_zip = os.path.join(base, "empty.zip")
        assert pack(empty, empty_zip) == []
        with zipfile.ZipFile(empty_zip) as archive:
            assert archive.namelist() == []
