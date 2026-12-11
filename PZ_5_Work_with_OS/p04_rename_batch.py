import os
import tempfile


def rename_batch(root, apply=False):
    plan = []
    with os.scandir(root) as entries:
        for entry in entries:
            if entry.is_symlink() or not entry.is_file(follow_symlinks=False):
                continue
            name = entry.name
            if os.path.splitext(name)[1].lower() != ".cut":
                continue
            if name.startswith("frame-"):
                continue
            plan.append((name, "frame-" + name))
    plan.sort()
    for _, new in plan:
        if os.path.lexists(os.path.join(root, new)):
            raise FileExistsError(new)
    if apply:
        for old, new in plan:
            os.rename(os.path.join(root, old), os.path.join(root, new))
    return plan


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as base:
        root = os.path.join(base, "in")
        os.mkdir(root)
        for name in ["a.cut", "b.cut", "frame-done.cut", "note.other", "d.CUT"]:
            with open(os.path.join(root, name), "w") as file:
                file.write(name)
        os.symlink(os.path.join(root, "a.cut"), os.path.join(root, "link.cut"))

        plan = rename_batch(root)
        assert plan[0] == ("a.cut", "frame-a.cut")
        assert plan == [("a.cut", "frame-a.cut"), ("b.cut", "frame-b.cut"), ("d.CUT", "frame-d.CUT")]
        assert sorted(os.listdir(root)) == ["a.cut", "b.cut", "d.CUT", "frame-done.cut", "link.cut", "note.other"]

        assert rename_batch(root, apply=True) == plan
        assert "frame-a.cut" in os.listdir(root) and "a.cut" not in os.listdir(root)
        assert rename_batch(root) == []

        other = os.path.join(base, "other")
        os.mkdir(other)
        for name in ["a.cut", "b.cut", "c.cut", "frame-c.cut"]:
            with open(os.path.join(other, name), "w") as file:
                file.write(name)
        os.remove(os.path.join(other, "frame-c.cut"))
        with open(os.path.join(other, "frame-z.cut"), "w") as file:
            file.write("z")
        os.rename(os.path.join(other, "c.cut"), os.path.join(other, "z.cut"))
        before = sorted(os.listdir(other))
        try:
            rename_batch(other, apply=True)
        except FileExistsError:
            pass
        else:
            raise AssertionError
        assert sorted(os.listdir(other)) == before
