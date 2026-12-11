import os
import tempfile


def fail(error):
    raise error


def inventory(root):
    found = []
    for folder, dirs, files in os.walk(root, onerror=fail):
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
                found.append(os.path.relpath(full, root).replace(os.sep, "/"))
    found.sort()
    return found


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as base:
        def make(relative, size=0):
            path = os.path.join(base, "in", *relative.split("/"))
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "wb") as file:
                file.write(b"x" * size)

        for name, size in [
            ("a.cut", 4),
            ("z.cut", 0),
            ("north/b.CUT", 7),
            ("north/sub/c.cut", 7),
            ("drafts/old.cut", 9),
            ("north/drafts/old.cut", 9),
            ("note.other", 3),
            ("north/note.txt", 1),
        ]:
            make(name, size)
        root = os.path.join(base, "in")
        assert inventory(root) == ["a.cut", "north/b.CUT", "north/sub/c.cut", "z.cut"]

        os.symlink(os.path.join(root, "a.cut"), os.path.join(root, "link.cut"))
        os.symlink(os.path.join(root, "north"), os.path.join(root, "linkdir"))
        assert inventory(root) == ["a.cut", "north/b.CUT", "north/sub/c.cut", "z.cut"]

        empty = os.path.join(base, "empty")
        os.mkdir(empty)
        assert inventory(empty) == []

        try:
            inventory(os.path.join(base, "missing"))
        except FileNotFoundError:
            pass
        else:
            raise AssertionError
